# from flask import Flask, render_template, request, jsonify
# import os
# from app.services.retriever import retrieve
# from app.services.llm import generate_answer

# BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# app = Flask(
#     __name__,
#     template_folder=os.path.join(BASE_DIR, "frontend", "templates"),
#     static_folder=os.path.join(BASE_DIR, "frontend", "static")
# )

# @app.route("/")
# def home():
#     return render_template("index.html")

# @app.route("/chat", methods=["POST"])
# def chat():
#     data = request.get_json(silent=True) or {}
#     question = (data.get("q") or data.get("question") or "").strip()
#     if not question:
#         return jsonify({"error": "Missing question"}), 400
#     chunks = retrieve(question, top_k=3)
#     answer = generate_answer(question, chunks)
#     return jsonify({"question": question, "answer": answer})

# if __name__ == "__main__":
#     app.run(port=3000, debug=True, use_reloader=False)

from app.app import app

if __name__ == "__main__":
    app.run(port=3000, debug=True, use_reloader=False)