async function sendMessage() {

    const input = document.getElementById("user-input");
    const chatBox = document.getElementById("chat-box");

    const userMessage = input.value;

    if (!userMessage) return;

    // Show user message
    chatBox.innerHTML += `
        <div class="message user">
            ${userMessage}
        </div>
    `;

    // Send to backend
    const response = await fetch("http://127.0.0.1:8000/chat", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            message: userMessage
        })
    });

    const data = await response.json();

    // Show bot reply
    chatBox.innerHTML += `
        <div class="message bot">
            ${data.reply}
        </div>
    `;

    input.value = "";
      // Auto scroll
    chatBox.scrollTop = chatBox.scrollHeight;
}