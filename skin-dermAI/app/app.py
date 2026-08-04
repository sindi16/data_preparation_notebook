from flask import Flask, request, jsonify, render_template, session, redirect, url_for, make_response
from flask_sqlalchemy import SQLAlchemy
from PIL import Image, ImageOps
from io import BytesIO
from werkzeug.security import generate_password_hash, check_password_hash
from app.services.retriever import retrieve
from app.services.llm import generate_answer
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv
import os
import base64
import uuid
import json
import threading
import requests as http_requests
import fal_client

load_dotenv()

os.environ["FAL_KEY"] = os.environ.get("FAL_KEY", "").strip()

print("FAL_KEY loaded:", bool(os.environ.get("FAL_KEY")))

BASE_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = BASE_DIR.parent if (BASE_DIR / "frontend").exists() is False else BASE_DIR

app = Flask(
    __name__,
    template_folder=str(PROJECT_ROOT / "frontend" / "templates"),
    static_folder=str(PROJECT_ROOT / "frontend" / "static")
)

app.secret_key = os.environ.get("SECRET_KEY", "change-this-secret-key")
app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get(
    "DATABASE_URL",
    f"sqlite:///{PROJECT_ROOT / 'instance' / 'dermAI.db'}"
)
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["UPLOAD_FOLDER"] = str(PROJECT_ROOT / "frontend" / "static" / "uploads")
app.config["SESSION_COOKIE_SECURE"] = False
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
app.config["PERMANENT_SESSION_LIFETIME"] = 2592000  # 30 days

db = SQLAlchemy(app)
# chat_memory = []


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(100), nullable=False)
    last_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(255), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    date_of_birth = db.Column(db.String(20), nullable=False)
    sex = db.Column(db.String(50), nullable=False)
    skin_type = db.Column(db.String(100), nullable=False)
    main_concern = db.Column(db.String(255), nullable=True)
    photo_path = db.Column(db.String(500), nullable=True)
    video_path = db.Column(db.String(500), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    extra_notes = db.Column(db.Text, nullable=True)
    routine = db.Column(db.Text, nullable=True)
    routine_updated_at = db.Column(db.DateTime, nullable=True)
    last_scan_json = db.Column(db.Text, nullable=True)
    last_scan_at = db.Column(db.DateTime, nullable=True)
    model_path = db.Column(db.String(500), nullable=True)
    chat_history_json = db.Column(db.Text, nullable=True)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)


with app.app_context():
    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
    os.makedirs(PROJECT_ROOT / "instance", exist_ok=True)
    db.create_all()

def get_user_chat_history(user):
    if not user or not user.chat_history_json:
        return []
    try:
        data = json.loads(user.chat_history_json)
        return data if isinstance(data, list) else []
    except Exception:
        return []


def save_user_chat_history(user, history, limit=12):
    user.chat_history_json = json.dumps(history[-limit:])


def build_chat_context(user_dict):
    if not user_dict:
        return "Guest user. No saved profile."

    parts = [
        f"Name: {user_dict.get('first_name', '')} {user_dict.get('last_name', '')}".strip(),
        f"Date of birth: {user_dict.get('date_of_birth') or 'Unknown'}",
        f"Sex: {user_dict.get('sex') or 'Unknown'}",
        f"Skin type: {user_dict.get('skin_type') or 'Unknown'}",
        f"Main concern: {user_dict.get('main_concern') or 'Not specified'}",
        f"Extra notes: {user_dict.get('extra_notes') or 'None'}",
        f"Saved routine: {user_dict.get('routine') or 'None'}",
    ]

    last_scan = user_dict.get("last_scan") or []
    if last_scan:
        scan_summary = "; ".join(
            f"{item.get('label')}: {item.get('note')}"
            for item in last_scan[:10]
        )
        parts.append(f"Latest scan: {scan_summary}")

    return "\n".join(parts)

def is_valid_question(text: str) -> bool:
    text = text.strip()
    return len(text) >= 4 and sum(c.isalpha() for c in text) >= 3


FACEPP_BASE_URL = "https://api-us.faceplusplus.com"  # switch to https://api-cn.faceplusplus.com if you signed up via the China console
FACEPP_SKIN_TYPE_MAP = {0: "Oily", 1: "Dry", 2: "Normal", 3: "Combination"}


def format_skin_analysis(result):
    r = result.get("result", {}) or {}
    concerns = []

    health = r.get("health", {})
    if "value" in health:
        concerns.append({"key": "health", "label": "Skin Health Score", "detected": None, "note": f"{health['value']}/100"})

    skin_age = r.get("skin_age", {})
    if "value" in skin_age:
        concerns.append({"key": "skin_age", "label": "Estimated Skin Age", "detected": None, "note": f"{skin_age['value']} years"})

    skin_type = r.get("skin_type", {})
    if "skin_type" in skin_type:
        concerns.append({
            "key": "skin_type", "label": "Skin Type", "detected": None,
            "note": FACEPP_SKIN_TYPE_MAP.get(skin_type.get("skin_type"), "Unknown"),
        })

    binary_fields = [
        ("acne", "Acne"),
        ("skin_spot", "Skin Spots"),
        ("blackhead", "Blackheads"),
        ("mole", "Moles"),
        ("forehead_wrinkle", "Forehead Wrinkles"),
        ("crows_feet", "Crow's Feet"),
        ("eye_finelines", "Fine Lines (Eyes)"),
        ("glabella_wrinkle", "Glabella Wrinkles"),
        ("nasolabial_fold", "Nasolabial Folds"),
        ("left_dark_circle", "Dark Circles (Left)"),
        ("right_dark_circle", "Dark Circles (Right)"),
        ("left_eye_pouch", "Eye Pouches (Left)"),
        ("right_eye_pouch", "Eye Pouches (Right)"),
    ]
    for key, label in binary_fields:
        item = r.get(key)
        if not item or "value" not in item:
            continue
        concerns.append({
            "key": key, "label": label,
            "detected": item.get("value") == 1,
            "note": "Detected" if item.get("value") == 1 else "Not detected",
        })

    return concerns


def summarize_skin_analysis(concerns):
    if not concerns:
        return "Your scan completed, but I couldn't extract clear results this time — try again with good lighting and your face centered."

    info_lines = []
    flagged = []
    for c in concerns:
        if c["detected"] is None:
            info_lines.append(f"{c['label']}: {c['note']}")
        elif c["detected"]:
            flagged.append(c["label"])

    summary = "Here's your skin scan — " + "; ".join(info_lines) + "."
    if flagged:
        summary += " Areas detected: " + ", ".join(flagged) + "."
    else:
        summary += " No major concerns were flagged — nice!"
    return summary

ROUTINE_KEYWORDS = [
    "routine", "regimen", "regime",
    "skincare plan", "skin care plan", "schedule",
    "morning routine", "evening routine",
    "am routine", "pm routine"
]

def is_routine_request(text: str) -> bool:
    lowered = text.lower()
    return any(kw in lowered for kw in ROUTINE_KEYWORDS)

def save_base64_image(photo_data: str) -> str:
    """Crop photo, remove background via fal.ai (BiRefNet/Portrait), composite on white. Returns filename."""
    if "," in photo_data:
        photo_data = photo_data.split(",", 1)[1]

    image_bytes = base64.b64decode(photo_data)
    upload_folder = Path(app.config["UPLOAD_FOLDER"])

    img = Image.open(BytesIO(image_bytes)).convert("RGB")
    target_w, target_h = 280, 340
    img = ImageOps.fit(img, (target_w, target_h), method=Image.Resampling.LANCZOS, centering=(0.5, 0.35))

    final_filename = f"{uuid.uuid4().hex}.png"
    final_path = upload_folder / final_filename

    try:
        # Save cropped photo temporarily so we can upload it to fal
        temp_filename = f"{uuid.uuid4().hex}_tmp.jpg"
        temp_path = upload_folder / temp_filename
        img.save(temp_path, format="JPEG", quality=95)

        print("[FAL] Uploading photo for background removal...")
        photo_url = fal_client.upload_file(str(temp_path))

        print("[FAL] Calling birefnet (Portrait)...")
        bg_result = fal_client.subscribe(
            "fal-ai/birefnet",
            arguments={"image_url": photo_url, "model": "Portrait"},
        )
        cutout_url = bg_result["image"]["url"]
        print(f"[FAL] Cutout URL: {cutout_url}")

        resp = http_requests.get(cutout_url, timeout=60)
        cutout = Image.open(BytesIO(resp.content)).convert("RGBA")
        if cutout.size != (target_w, target_h):
            cutout = cutout.resize((target_w, target_h))

        white_bg = Image.new("RGBA", (target_w, target_h), (255, 255, 255, 255))
        white_bg.paste(cutout, (0, 0), cutout)
        white_bg.convert("RGB").save(final_path, format="PNG")
        print(f"[FAL] Saved white-bg portrait: {final_path}")

        os.remove(temp_path)

    except Exception as e:
        print(f"[FAL] Background removal failed, falling back to plain crop: {e}")
        img.save(final_path, format="PNG")

    return final_filename


def generate_live_portrait(user_id: int, photo_filename: str):
    """Background thread: animate the white-bg portrait via fal.ai live-portrait/image."""
    print(f"[LIVEPORTRAIT] Thread started for user {user_id}, file {photo_filename}")
    try:
        upload_folder = Path(app.config["UPLOAD_FOLDER"])
        photo_path = upload_folder / photo_filename

        print("[LIVEPORTRAIT] Uploading portrait...")
        photo_url = fal_client.upload_file(str(photo_path))

        print("[LIVEPORTRAIT] Calling live-portrait/image...")
        result = fal_client.subscribe(
            "fal-ai/live-portrait/image",
            arguments={"image_url": photo_url},
        )
        print(f"[LIVEPORTRAIT] Result: {result}")

        media = result.get("video") or result.get("image")
        if not media or "url" not in media:
            raise ValueError(f"Unexpected result shape: {result}")

        result_url = media["url"]
        content_type = (media.get("content_type") or "").lower()

        if "video" in content_type or result_url.lower().endswith((".mp4", ".webm", ".mov")):
            ext = "mp4"
        elif result_url.lower().endswith(".png") or "png" in content_type:
            ext = "png"
        else:
            ext = "jpg"

        out_filename = f"{uuid.uuid4().hex}.{ext}"
        out_path = upload_folder / out_filename

        resp = http_requests.get(result_url, timeout=120)
        with open(out_path, "wb") as f:
            f.write(resp.content)

        print(f"[LIVEPORTRAIT] Saved: {out_filename}")

        with app.app_context():
            user = db.session.get(User, user_id)
            if user:
                user.video_path = out_filename
                db.session.commit()
                print(f"[LIVEPORTRAIT] Updated user {user_id}")

    except Exception as e:
        import traceback
        print(f"[LIVEPORTRAIT] ERROR: {e}")
        print(traceback.format_exc())


def _video_kind(filename):
    if not filename:
        return None
    ext = filename.rsplit(".", 1)[-1].lower()
    return "video" if ext in ("mp4", "webm", "mov") else "image"


def current_user_dict():
    user_id = session.get("user_id")
    if not user_id:
        return None
    user = db.session.get(User, user_id)
    if not user:
        session.clear()
        return None
    video_filename = Path(user.video_path).name if user.video_path else None
    return {
        "id": user.id,
        "first_name": user.first_name,
        "last_name": user.last_name,
        "email": user.email,
        "date_of_birth": user.date_of_birth,
        "sex": user.sex,
        "skin_type": user.skin_type,
        "main_concern": user.main_concern,
        "extra_notes": user.extra_notes,
        "photo_path": Path(user.photo_path).name if user.photo_path else None,
        "video_path": video_filename,
        "video_kind": _video_kind(video_filename),
        "created_at": user.created_at.isoformat(),
        "routine": user.routine,
        "routine_updated_at": user.routine_updated_at.isoformat() if user.routine_updated_at else None,
        "last_scan": json.loads(user.last_scan_json) if user.last_scan_json else None,
        "last_scan_at": user.last_scan_at.isoformat() if user.last_scan_at else None,
        "model_path": Path(user.model_path).name if user.model_path else None,
    }

def generate_3d_model(user_id: int, photo_filename: str):
    print(f"[3DMODEL] Thread started for user {user_id}")
    try:
        upload_folder = Path(app.config["UPLOAD_FOLDER"])
        photo_path = upload_folder / photo_filename

        print("[3DMODEL] Uploading photo...")
        photo_url = fal_client.upload_file(str(photo_path))

        print("[3DMODEL] Calling tripo3d...")
        result = fal_client.subscribe(
            "fal-ai/tripo3d/v2.5/image-to-3d",
            arguments={
                "image_url": photo_url,
                "texture_quality": "standard",
                "remove_background": False,  # already done by BiRefNet
            },
        )
        print(f"[3DMODEL] Result keys: {list(result.keys())}")

        model_url = result.get("model_url") or (result.get("model") or {}).get("url")
        if not model_url:
            raise ValueError(f"No model URL in result: {result}")

        out_filename = f"{uuid.uuid4().hex}.glb"
        out_path = upload_folder / out_filename
        resp = http_requests.get(model_url, timeout=120)
        with open(out_path, "wb") as f:
            f.write(resp.content)

        print(f"[3DMODEL] Saved: {out_filename}")

        with app.app_context():
            user = db.session.get(User, user_id)
            if user:
                user.model_path = out_filename
                db.session.commit()
                print(f"[3DMODEL] Updated user {user_id}")

    except Exception as e:
        import traceback
        print(f"[3DMODEL] ERROR: {e}")
        print(traceback.format_exc())


# @app.route("/", methods=["GET"])
# def home():
#     user = current_user_dict()
#     response = make_response(render_template("index.html", user=user))
#     response.headers['Cache-Control'] = 'no-cache, no-store, must-revalidate, public, max-age=0'
#     response.headers['Pragma'] = 'no-cache'
#     response.headers['Expires'] = '0'
#     return response
@app.route("/", methods=["GET"])
def home():
    response = make_response(render_template(
        "index.html",
        user=current_user_dict()
    ))
    response.headers['Cache-Control'] = 'no-cache, no-store, must-revalidate, public, max-age=0'
    response.headers['Pragma'] = 'no-cache'
    response.headers['Expires'] = '0'
    return response


@app.route("/dashboard", methods=["GET"])
def dashboard():
    user = current_user_dict()
    if not user:
        return jsonify({"error": "Not authenticated"}), 401
    return render_template("dashboard.html", user=user)


@app.route("/skin", methods=["GET"])
def skin():
    return render_template("skin.html", user=current_user_dict())


@app.route("/transform", methods=["GET"])
def transform():
    return render_template("transform.html", user=current_user_dict())


@app.route("/guidance", methods=["GET"])
def guidance():
    return render_template("guidance.html", user=current_user_dict())


@app.route("/philosophy", methods=["GET"])
def philosophy():
    return render_template("philosophy.html", user=current_user_dict())


@app.route("/signin", methods=["GET"])
def signin():
    return render_template("signin.html", user=current_user_dict())


@app.route("/register", methods=["GET"])
def register_page():
    return render_template("register.html", user=current_user_dict())


@app.route("/register", methods=["POST"])
def register():
    data = request.get_json(silent=True) or {}
    required_fields = ["first_name", "last_name", "email", "password", "date_of_birth", "sex", "skin_type"]
    missing = [f for f in required_fields if not data.get(f)]
    if missing:
        return jsonify({"error": f"Missing fields: {', '.join(missing)}"}), 400

    email = data["email"].strip().lower()
    if User.query.filter_by(email=email).first():
        return jsonify({"error": "An account with this email already exists."}), 400

    if str(data.get("photo_confirmed", "0")) != "1":
        return jsonify({"error": "Please confirm the captured photo before registering."}), 400

    photo_data = (data.get("photo_data") or "").strip()
    if not photo_data:
        return jsonify({"error": "Missing photo data."}), 400

    try:
        photo_filename = save_base64_image(photo_data)
    except Exception as e:
        print(f"[REGISTER] Photo save error: {e}")
        return jsonify({"error": "Invalid photo data."}), 400

    user = User(
        first_name=data["first_name"].strip(),
        last_name=data["last_name"].strip(),
        email=email,
        date_of_birth=data["date_of_birth"].strip(),
        sex=data["sex"].strip(),
        skin_type=data["skin_type"].strip(),
        main_concern=(data.get("main_concern") or "").strip() or None,
        extra_notes=(data.get("extra_notes") or "").strip() or None,
        photo_path=photo_filename,
    )
    user.set_password(data["password"])
    db.session.add(user)
    db.session.commit()

    threading.Thread(
        target=generate_live_portrait,
        args=(user.id, photo_filename),
        daemon=True
    ).start()

    threading.Thread(
        target=generate_3d_model,
        args=(user.id, photo_filename),
        daemon=True
    ).start()

    session.permanent = True
    session["user_id"] = user.id
    session["user_email"] = user.email
    session["user_name"] = f"{user.first_name} {user.last_name}"

    return jsonify({
        "message": "Registration successful",
        "redirect": url_for("home"),
        "user": current_user_dict(),
    }), 200


@app.route("/model_ready", methods=["GET"])
def model_ready():
    user = current_user_dict()
    if not user:
        return jsonify({"ready": False}), 200
    return jsonify({
        "ready": bool(user.get("model_path")),
        "model_path": user.get("model_path"),
    }), 200

@app.route("/login", methods=["POST"])
def login():
    data = request.get_json(silent=True) or {}
    email = (data.get("email") or "").strip().lower()
    password = data.get("password") or ""
    if not email or not password:
        return jsonify({"error": "Missing email or password."}), 400
    user = User.query.filter_by(email=email).first()
    if not user or not user.check_password(password):
        return jsonify({"error": "Invalid email or password."}), 401

    session.permanent = True
    session["user_id"] = user.id
    session["user_email"] = user.email
    session["user_name"] = f"{user.first_name} {user.last_name}"

    return jsonify({
        "message": "Login successful",
        "redirect": url_for("home"),
        "user": current_user_dict(),
    }), 200


@app.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return jsonify({"message": "Logged out", "redirect": "/"}), 200


@app.route("/me", methods=["GET"])
def me():
    user = current_user_dict()
    if not user:
        return jsonify({"authenticated": False}), 200
    return jsonify({"authenticated": True, "user": user}), 200

@app.route("/profile/update", methods=["POST"])
def update_profile():
    user_id = session.get("user_id")
    if not user_id:
        return jsonify({"error": "Not authenticated"}), 401
    user = db.session.get(User, user_id)
    if not user:
        return jsonify({"error": "Not authenticated"}), 401

    data = request.get_json(silent=True) or {}

    if "first_name" in data and data["first_name"].strip():
        user.first_name = data["first_name"].strip()
    if "last_name" in data and data["last_name"].strip():
        user.last_name = data["last_name"].strip()
    if "sex" in data and data["sex"].strip():
        user.sex = data["sex"].strip()
    if "skin_type" in data and data["skin_type"].strip():
        user.skin_type = data["skin_type"].strip()
    if "main_concern" in data:
        user.main_concern = data["main_concern"].strip() or None
    if "extra_notes" in data:
        user.extra_notes = data["extra_notes"].strip() or None

    db.session.commit()
    return jsonify({"message": "Profile updated", "user": current_user_dict()}), 200

@app.route("/video_ready", methods=["GET"])
def video_ready():
    user = current_user_dict()
    if not user:
        return jsonify({"ready": False}), 200
    return jsonify({
        "ready": bool(user.get("video_path")),
        "video_path": user.get("video_path"),
        "kind": user.get("video_kind"),
    }), 200


# @app.route("/chat", methods=["POST"])
# def chat():
#     data = request.get_json(silent=True) or {}
#     question = (data.get("q") or data.get("question") or "").strip()
#     if not question:
#         return jsonify({"error": "Missing question"}), 400
#     if not is_valid_question(question):
#         return jsonify({
#             "question": question,
#             "answer": "Please ask a clear skincare-related question. I cannot understand this input."
#         }), 400
#     chunks = retrieve(question, top_k=3)
#     answer = generate_answer(question, chunks)
#     chat_memory.append({"question": question, "answer": answer, "created_at": datetime.utcnow().isoformat()})
#     return jsonify({"question": question, "answer": answer, "retrieved_chunks": chunks}), 200
@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    question = (data.get("q") or data.get("question") or "").strip()

    if not question:
        return jsonify({"error": "Missing question"}), 400

    if not is_valid_question(question):
        return jsonify({
            "question": question,
            "answer": "Please ask a clear skincare-related question. I cannot understand this input."
        }), 400

    user_id = session.get("user_id")
    user = db.session.get(User, user_id) if user_id else None
    user_dict = current_user_dict()

    chunks = retrieve(question, top_k=3)
    history = get_user_chat_history(user) if user else []
    user_context = build_chat_context(user_dict)
    wants_routine = is_routine_request(question)

    answer = generate_answer(
        question=question,
        chunks=chunks,
        user_context=user_context,
        chat_history=history,
        force_routine_format=wants_routine
    )

    saved_to_profile = False

    if user:
        history.append({
            "question": question,
            "answer": answer,
            "created_at": datetime.utcnow().isoformat()
        })
        save_user_chat_history(user, history)

        if wants_routine:
            user.routine = answer
            user.routine_updated_at = datetime.utcnow()
            saved_to_profile = True

        db.session.commit()

    return jsonify({
        "question": question,
        "answer": answer,
        "retrieved_chunks": chunks,
        "saved_to_profile": saved_to_profile,
        "routine": user.routine if user else None
    }), 200


@app.route("/skin_scan", methods=["POST"])
def skin_scan():
    data = request.get_json(silent=True) or {}
    photo_data = (data.get("photo_data") or "").strip()
    if not photo_data:
        return jsonify({"error": "Missing photo data."}), 400

    photo_b64 = photo_data.split(",", 1)[1] if "," in photo_data else photo_data

    api_key = os.environ.get("FACEPP_API_KEY")
    api_secret = os.environ.get("FACEPP_API_SECRET")
    if not api_key or not api_secret:
        return jsonify({"error": "Skin analysis is not configured on the server."}), 500

    try:
        resp = http_requests.post(
            f"{FACEPP_BASE_URL}/facepp/v1/skinanalyze",
            data={"api_key": api_key, "api_secret": api_secret, "image_base64": photo_b64},
            timeout=30,
        )
        result = resp.json()
        print(f"[SKINSCAN] Face++ response keys: {list(result.keys())}")

        if "error_message" in result:
            print(f"[SKINSCAN] Face++ error: {result['error_message']}")
            return jsonify({"error": result["error_message"]}), 400

    except Exception as e:
        print(f"[SKINSCAN] ERROR: {e}")
        return jsonify({"error": "Skin analysis failed. Please try again."}), 500

    concerns = format_skin_analysis(result)
    summary = summarize_skin_analysis(concerns)

    user_id = session.get("user_id")
    if user_id:
        user = db.session.get(User, user_id)
        if user:
            user.last_scan_json = json.dumps(concerns)
            user.last_scan_at = datetime.utcnow()
            db.session.commit()

    return jsonify({"concerns": concerns, "summary": summary}), 200


@app.route("/memory", methods=["GET"])
def memory():
    user_id = session.get("user_id")
    if not user_id:
        return jsonify([]), 200
    user = db.session.get(User, user_id)
    return jsonify(get_user_chat_history(user)), 200


@app.route("/memory/clear", methods=["POST"])
def clear_memory():
    user_id = session.get("user_id")
    if not user_id:
        return jsonify({"message": "No active user memory"}), 200

    user = db.session.get(User, user_id)
    if user:
        user.chat_history_json = json.dumps([])
        db.session.commit()

    return jsonify({"message": "Memory cleared"}), 200


@app.route("/users", methods=["GET"])
def users():
    all_users = User.query.order_by(User.created_at.desc()).all()
    return jsonify([
        {
            "id": u.id,
            "first_name": u.first_name,
            "last_name": u.last_name,
            "email": u.email,
            "skin_type": u.skin_type,
            "photo_path": Path(u.photo_path).name if u.photo_path else None,
            "video_path": Path(u.video_path).name if u.video_path else None,
            "created_at": u.created_at.isoformat(),
        }
        for u in all_users
    ]), 200


if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)