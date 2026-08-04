from datetime import datetime
import time

# =========================
# MEMORY STORAGE FOR METRICS
# =========================
chat_logs = []


# =========================
# LOG ONE INTERACTION
# =========================
def log_interaction(question, answer, chunks, start_time=None):
    """
    Stores one chatbot interaction for later analysis.

    We store:
    - question: user input
    - answer: LLM response
    - retrieved_chunks: how many chunks were used
    - timestamp: when request happened
    - response_time: how fast system responded
    """

    # calculate response time if start_time is provided
    response_time = None
    if start_time:
        response_time = round(time.time() - start_time, 3)

    chat_logs.append({
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "question": question,
        "answer": answer,
        "retrieved_chunks": len(chunks),
        "response_time_sec": response_time
    })


# =========================
# GET ALL LOGS
# =========================
def get_logs():
    """
    Returns all stored chatbot interactions.
    """
    return chat_logs


# =========================
# CLEAR LOGS
# =========================
def clear_logs():
    """
    Deletes all logs (reset metrics).
    """
    chat_logs.clear()


# =========================
# SIMPLE ANALYTICS (BASIC METRICS)
# =========================
def get_basic_stats():
    """
    Very simple performance metrics for dashboard later.
    """

    total = len(chat_logs)

    if total == 0:
        return {
            "total_queries": 0,
            "avg_chunks": 0,
            "avg_response_time": 0
        }

    avg_chunks = sum(log["retrieved_chunks"] for log in chat_logs) / total

    response_times = [
        log["response_time_sec"]
        for log in chat_logs
        if log["response_time_sec"] is not None
    ]

    avg_response_time = (
        sum(response_times) / len(response_times)
        if response_times else 0
    )

    return {
        "total_queries": total,
        "avg_chunks": round(avg_chunks, 2),
        "avg_response_time": round(avg_response_time, 3)
    }