from flask import Blueprint, request, jsonify

from services.study_service import (
    get_answer,
    get_summary,
    get_quiz,
    get_solution,
    create_study_plan
)

api = Blueprint("api", __name__)


@api.route("/ask", methods=["POST"])
def ask():
    data = request.get_json(silent=True) or {}

    question = data.get("question", "").strip()

    if not question:
        return jsonify({"error": "Please enter a question."}), 400

    answer = get_answer(question)

    return jsonify({"answer": answer})


@api.route("/summarize", methods=["POST"])
def summarize():
    data = request.get_json(silent=True) or {}

    notes = data.get("notes", "").strip()

    if not notes:
        return jsonify({"error": "Please enter your notes."}), 400

    summary = get_summary(notes)

    return jsonify({"summary": summary})


@api.route("/quiz", methods=["POST"])
def quiz():
    data = request.get_json(silent=True) or {}

    topic = data.get("topic", "").strip()

    if not topic:
        return jsonify({"error": "Please enter a topic."}), 400

    result = get_quiz(topic)

    return jsonify({"quiz": result})


@api.route("/solve", methods=["POST"])
def solve():
    data = request.get_json(silent=True) or {}

    question = data.get("question", "").strip()

    if not question:
        return jsonify({"error": "Please enter your doubt."}), 400

    solution = get_solution(question)

    return jsonify({"solution": solution})


@api.route("/plan", methods=["POST"])
def plan():
    data = request.get_json(silent=True) or {}

    subjects = data.get("subjects", [])

    if not isinstance(subjects, list):
        return jsonify({"error": "Subjects must be a list."}), 400

    subjects = [
        subject.strip()
        for subject in subjects
        if isinstance(subject, str) and subject.strip()
    ]

    try:
        hours = float(data.get("hours", 0))

        study_plan = create_study_plan(subjects, hours)

        return jsonify({"plan": study_plan})

    except (ValueError, TypeError):
        return jsonify({"error": "Please enter valid study hours."}), 400