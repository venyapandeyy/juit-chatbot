// Get the chat box and input box
const chatBox = document.getElementById("chatBox");
const userInput = document.getElementById("userInput");


// ------------------------------------
// Send message to the AI
// ------------------------------------

async function sendMessage() {

    const question = userInput.value.trim();

    // Don't send an empty message
    if (question === "") {
        return;
    }

    // Display user's message
    addUserMessage(question);

    // Clear input
    userInput.value = "";

    // Show temporary thinking message
    const thinkingMessage = addBotMessage("Thinking... 🤔");


    try {

        // Send question to Flask backend
        const response = await fetch(
            "http://127.0.0.1:5000/chat",
            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    message: question
                })
            }
        );


        // Convert response into JSON
        const data = await response.json();


        // Remove "Thinking..."
        thinkingMessage.remove();


        // Display AI response
        addBotMessage(
            data.answer
        );


        console.log(
            "Predicted Intent:",
            data.intent
        );

        console.log(
            "Confidence:",
            data.confidence + "%"
        );


    } catch (error) {

        thinkingMessage.remove();

        addBotMessage(
            "Sorry, I couldn't connect to the AI server. Please make sure the Python server is running."
        );

        console.error(error);
    }
}


// ------------------------------------
// Add user message
// ------------------------------------

function addUserMessage(message) {

    const div = document.createElement("div");

    div.className = "user-message";

    div.innerText = message;

    chatBox.appendChild(div);

    // Scroll to bottom
    chatBox.scrollTop = chatBox.scrollHeight;
}


// ------------------------------------
// Add bot message
// ------------------------------------

function addBotMessage(message) {

    const div = document.createElement("div");

    div.className = "bot-message";

    div.innerHTML = `
        <strong>🤖 JUIT Assistant</strong>
        <p>${message}</p>
    `;

    chatBox.appendChild(div);

    // Scroll to bottom
    chatBox.scrollTop = chatBox.scrollHeight;

    return div;
}


// ------------------------------------
// Quick question buttons
// ------------------------------------

function askQuestion(question) {

    userInput.value = question;

    sendMessage();
}


// ------------------------------------
// Press Enter to send
// ------------------------------------

function handleEnter(event) {

    if (event.key === "Enter") {

        sendMessage();

    }
}