
let questions = [
    {
        question: "Which language makes webpages interactive?",
        options: ["HTML", "CSS", "JavaScript", "SQL"],
        answer: "JavaScript"
    },
    {
        question: "Which keyword declares a block-scoped variable that can be reassigned?",
        options: ["let", "const", "return", "function"],
        answer: "let"
    },
    {
        question: "Which method selects an element by its ID?",
        options: [
            "getElementById()",
            "getClass()",
            "queryText()",
            "selectId()"
        ],
        answer: "getElementById()"
    }
];

let currentQuestion = 0;
let score = 0;

function loadQuestion() {
    let q = questions[currentQuestion];

    document.getElementById("question").innerHTML =
        q.question;

    let output = "";

    for (let i = 0; i < q.options.length; i++) {
        output += `
            <label class="option">
                <input type="radio" name="answer"
                       value="${q.options[i]}">
                ${q.options[i]}
            </label>
        `;
    }

    document.getElementById("options").innerHTML = output;
    document.getElementById("result").innerHTML = "";
}

function checkAnswer() {
    let selected = document.querySelector(
        'input[name="answer"]:checked'
    );

    if (selected == null) {
        document.getElementById("result").innerHTML =
            "Please select an answer";
        return;
    }

    if (selected.value == questions[currentQuestion].answer) {
        score++;
    }

    currentQuestion++;

    if (currentQuestion < questions.length) {
        loadQuestion();
    } else {
        document.getElementById("question").innerHTML =
            "Quiz Completed!";

        document.getElementById("options").innerHTML = "";

        document.getElementById("submitBtn").style.display = "none";

        document.getElementById("result").innerHTML =
            "Your score: " + score + " / " + questions.length;
    }
}

loadQuestion();
