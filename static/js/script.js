const sendBtn = document.getElementById("send-btn");
const resetBtn = document.getElementById("reset-btn");
const userInput = document.getElementById("user-input");
const chatBox = document.getElementById("chat-box");
userInput.addEventListener("keypress", function(event) {

    if(event.key === "Enter") {
        sendBtn.click();
    }

});

sendBtn.addEventListener("click", function () {

    const message = userInput.value;

    if(message.trim() === ""){
        return;
    }

    chatBox.innerHTML += `
        <div class="user-message">
            👤${message}
        </div>
    `;
chatBox.scrollTop = chatBox.scrollHeight;
  userInput.value = "";
chatBox.innerHTML += `
    <div class="bot-message" id="loading">
       🤖  Thinking...
       <span class="typing">
            <span>.</span>
            <span>.</span>
            <span>.</span>
        </span>
    </div>
`;
chatBox.scrollTop = chatBox.scrollHeight;
    fetch("/chat", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            message: message
        })
    })
    .then(response => response.json())
    .then(data => {
    document.getElementById("loading").remove(); 
        chatBox.innerHTML += `
            <div class="bot-message">
                🤖${data.response}
            </div>
        `;

    });

});
resetBtn.addEventListener("click", function () {

    fetch("/reset", {
        method: "POST"
    })
    .then(response => response.json())
    .then(data => {

        chatBox.innerHTML = "";

        chatBox.innerHTML += `
            <div class="bot-message">
                New Interview Started!
            </div>
        `;

    });

});