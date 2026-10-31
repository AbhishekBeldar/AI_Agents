
import os
from google import genai


def generate_response(prompt):
    """
    Generate an AI response using Gemini.
    If the API key is unavailable, use a basic fallback.
    """

    api_key = os.getenv("GEMINI_API_KEY")

    if api_key:
        try:
            client = genai.Client(api_key=api_key)

            response = client.models.generate_content(
                model="gemini-3.6-flash",
                contents=prompt
            )

            return response.text

        except Exception as e:
            return f"AI service error: {str(e)}"

    return basic_response(prompt)


def basic_response(prompt):
    """Basic fallback when no Gemini API key is configured."""

    return (
        "StudyBuddy response:\n\n"
        "Your question is: " + prompt +
        "\n\nAdd your Gemini API key to the .env file "
        "to enable AI-generated answers."
    )


def ask_question(question):
    prompt = f"""
    You are StudyBuddy, a friendly AI study assistant.

    Answer the following academic question clearly.

    Requirements:
    - Use simple English.
    - Explain step by step where necessary.
    - Give examples wherever useful.
    - Keep the answer well organized.

    Student's question: {question}
    """

    return generate_response(prompt)


def summarize_notes(notes):
    prompt = f"""
    You are StudyBuddy, an academic notes summarizer.

    Summarize the following notes.

    Requirements:
    - Identify the main concepts.
    - Use simple language.
    - Include important points.
    - Use bullet points.
    - Do not remove important information.

    Notes:
    {notes}
    """

    return generate_response(prompt)


def generate_quiz(topic):
    prompt = f"""
    You are StudyBuddy, a quiz generator.

    Generate 5 multiple-choice questions about: {topic}

    For every question:
    - Give four options (A, B, C, D).
    - Mention the correct answer.
    - Provide a short explanation.

    Use simple and understandable language.
    """

    return generate_response(prompt)


def solve_doubt(question):
    prompt = f"""
    You are StudyBuddy, a patient academic doubt-solving assistant.

    Explain the following doubt step by step.

    Requirements:
    - Start with the basic concept.
    - Explain each step clearly.
    - Include a simple example.
    - End with a short conclusion.

    Student's doubt: {question}
    """

    return generate_response(prompt)
