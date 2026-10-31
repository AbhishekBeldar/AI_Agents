from ai_logic.assistant import (
    ask_question,
    summarize_notes,
    generate_quiz,
    solve_doubt
)


def get_answer(question):
    return ask_question(question)


def get_summary(notes):
    return summarize_notes(notes)


def get_quiz(topic):
    return generate_quiz(topic)


def get_solution(question):
    return solve_doubt(question)


def create_study_plan(subjects, hours):
    """
    Divide available study hours equally among subjects.
    """

    if not subjects:
        raise ValueError("Please enter at least one subject.")

    if hours <= 0:
        raise ValueError("Study hours must be greater than zero.")

    hours_per_subject = hours / len(subjects)

    plan = []

    for subject in subjects:
        plan.append({
            "subject": subject,
            "hours": round(hours_per_subject, 2)
        })

    return plan