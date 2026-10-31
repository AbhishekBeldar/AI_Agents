async function callAPI(endpoint, data, resultId) {

    const resultElement = document.getElementById(resultId);

    resultElement.style.display = "block";
    resultElement.textContent = "StudyBuddy is processing your request...";

    try {

        const response = await fetch(`/api/${endpoint}`, {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(data)

        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || "Something went wrong.");
        }

        return result;

    } catch (error) {

        resultElement.textContent = "Error: " + error.message;

        return null;
    }
}


async function askQuestion() {

    const question = document.getElementById("question").value.trim();

    if (!question) {
        alert("Please enter your question.");
        return;
    }

    const result = await callAPI(
        "ask",
        { question: question },
        "answer"
    );

    if (result) {
        document.getElementById("answer").textContent = result.answer;
    }
}


async function summarizeNotes() {

    const notes = document.getElementById("notes").value.trim();

    if (!notes) {
        alert("Please enter your notes.");
        return;
    }

    const result = await callAPI(
        "summarize",
        { notes: notes },
        "summary"
    );

    if (result) {
        document.getElementById("summary").textContent = result.summary;
    }
}


async function generateQuiz() {

    const topic = document.getElementById("topic").value.trim();

    if (!topic) {
        alert("Please enter a topic.");
        return;
    }

    const result = await callAPI(
        "quiz",
        { topic: topic },
        "quiz"
    );

    if (result) {
        document.getElementById("quiz").textContent = result.quiz;
    }
}


async function generatePlan() {

    const subjectsInput = document.getElementById("subjects").value.trim();

    const hours = Number(document.getElementById("hours").value);

    if (!subjectsInput || !Number.isFinite(hours) || hours <= 0) {
        alert("Please enter subjects and valid study hours.");
        return;
    }

    const subjects = subjectsInput
        .split(",")
        .map(subject => subject.trim())
        .filter(subject => subject.length > 0);

    if (subjects.length === 0) {
        alert("Please enter at least one subject.");
        return;
    }

    const result = await callAPI(
        "plan",
        {
            subjects: subjects,
            hours: hours
        },
        "plan"
    );

    if (result) {

        const planText = result.plan.map(item =>
            `${item.subject}: ${item.hours} hours`
        ).join("\n");

        document.getElementById("plan").textContent = planText;
    }
}


async function solveDoubt() {

    const question = document.getElementById("doubt").value.trim();

    if (!question) {
        alert("Please enter your doubt.");
        return;
    }

    const result = await callAPI(
        "solve",
        { question: question },
        "solution"
    );

    if (result) {
        document.getElementById("solution").textContent = result.solution;
    }
}