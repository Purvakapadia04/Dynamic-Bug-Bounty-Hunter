async function sendMessage() {

    const messageBox = document.getElementById("message");
    const chatArea = document.getElementById("chatArea");

    const message = messageBox.value.trim();

    if (message === "") return;

    const time = new Date().toLocaleTimeString([], {
        hour: "2-digit",
        minute: "2-digit"
    });

    // User Message
    chatArea.innerHTML += `
    <div class="message user">
        <div class="bubble">
            ${message}
            <div class="msg-time">${time}</div>
        </div>

        <div class="avatar user-avatar">
            You
        </div>
    </div>
    `;

    messageBox.value = "";
    chatArea.scrollTop = chatArea.scrollHeight;

    // Typing Indicator
    const typingId = "typing-" + Date.now();

    chatArea.innerHTML += `
    <div class="message ai" id="${typingId}">
        <div class="avatar">
            AI
        </div>

        <div class="bubble">
            <span class="typing">
                SmartAssist AI is typing
                <span class="dots">
                    <span>.</span>
                    <span>.</span>
                    <span>.</span>
                </span>
            </span>
        </div>
    </div>
    `;

    chatArea.scrollTop = chatArea.scrollHeight;

    // Send Request
    const formData = new FormData();
    formData.append("message", message);

    const response = await fetch("/chat-api", {
        method: "POST",
        body: formData
    });

    const data = await response.json();
    console.log("Response Status:", response.status);
    console.log("Response Data:", data);

    // Remove Typing Indicator
    const typingElement = document.getElementById(typingId);

    if (typingElement) {
        typingElement.remove();
    }

    // AI Response
    const aiId = "ai-" + Date.now();

    chatArea.innerHTML += `
    <div class="message ai">

        <div class="avatar">
            AI
        </div>

        <div class="bubble">

            <div id="${aiId}"></div>

            <div class="msg-time">${time}</div>

            <button
                class="copy-btn"
                onclick="copyMessage('${aiId}')"
            >
                Copy
            </button>

        </div>

    </div>
    `;

    const html = marked.parse(data.reply);

    document.getElementById(aiId).innerHTML = html;

    chatArea.scrollTop = chatArea.scrollHeight;
}


async function uploadFile() {

    const fileInput = document.getElementById("pdfFile");
    const chatArea = document.getElementById("chatArea");

    if (fileInput.files.length === 0) {
        alert("Please choose a file.");
        return;
    }

    const file = fileInput.files[0];

    const formData = new FormData();
    formData.append("file", file);

    chatArea.innerHTML += `
    <div class="message user">

        <div class="bubble">

            Uploaded File
            <br><br>

            <b>${file.name}</b>

        </div>

        <div class="avatar user-avatar">

            You

        </div>

    </div>
    `;

    chatArea.scrollTop = chatArea.scrollHeight;

    const loadingId = "upload-" + Date.now();

    chatArea.innerHTML += `
    <div class="message ai" id="${loadingId}">

        <div class="avatar">

            AI

        </div>

        <div class="bubble">

            Uploading document...

        </div>

    </div>
    `;

    chatArea.scrollTop = chatArea.scrollHeight;

    await new Promise(resolve => setTimeout(resolve, 800));

    document.querySelector(`#${loadingId} .bubble`).innerHTML =
        "Reading document...";

    await new Promise(resolve => setTimeout(resolve, 800));

    document.querySelector(`#${loadingId} .bubble`).innerHTML =
        "SmartAssist AI is analyzing your document...";

    const response = await fetch("/upload", {

        method: "POST",

        body: formData

    });

    const data = await response.json();

    document.getElementById(loadingId).remove();

    const time = new Date().toLocaleTimeString([], {

        hour: "2-digit",
        minute: "2-digit"

    });

    chatArea.innerHTML += `
    <div class="message ai">

        <div class="avatar">

            AI

        </div>

        <div class="bubble">

            <h3>Document Summary</h3>

            <br>

            <div>${data.summary}</div>

            <div class="msg-time">

                ${time}

            </div>

        </div>

    </div>
    `;

    chatArea.scrollTop = chatArea.scrollHeight;

}


function newChat() {

    const chatArea = document.getElementById("chatArea");

    chatArea.innerHTML = `

    <div class="message ai">

        Hello!

        <br><br>

        I'm SmartAssist AI.

        <br>

        How can I help you today?

    </div>

    `;

    document.getElementById("message").value = "";

}
// ----------------------------------
// Send message on Enter key
// ----------------------------------

document.addEventListener("DOMContentLoaded", () => {

    const messageInput = document.getElementById("message");

    messageInput.addEventListener("keydown", function (event) {

        if (event.key === "Enter") {

            event.preventDefault();

            sendMessage();

        }

    });

});