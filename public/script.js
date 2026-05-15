const input = document.getElementById("message");

input.addEventListener("keypress", function (event) {

    if (event.key === "Enter") {
        sendMessage();
    }

});

function setWeatherBackground(response) {

    const body = document.body;

    const text = response.toLowerCase();

    body.className = "";

    if (text.includes("rain")) {

        body.classList.add("rainy");

    } else if (text.includes("clear")) {

        body.classList.add("sunny");

    } else if (text.includes("cloud")) {

        body.classList.add("cloudy");

    } else if (text.includes("snow")) {

        body.classList.add("snowy");

    } else if (text.includes("thunder")) {

        body.classList.add("storm");

    } else {

        body.classList.add("default-weather");
    }
}

async function sendMessage() {

    const chatBox = document.getElementById("chat-box");

    const userMessage = input.value.trim();

    if (!userMessage) return;

    // USER MESSAGE

    chatBox.innerHTML += `
        <div class="message user">
            <strong>👤 You</strong><br><br>
            ${userMessage}
        </div>
    `;

    input.value = "";

    chatBox.scrollTop = chatBox.scrollHeight;

    // TYPING BUBBLE

    const loadingId = Date.now();

    chatBox.innerHTML += `
        <div class="message bot" id="${loadingId}">
            <strong>🤖 Weather AI</strong><br><br>
            Typing<span class="dots"></span>
        </div>
    `;

    chatBox.scrollTop = chatBox.scrollHeight;

    try {

        const response = await fetch("/api/chat", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                message: userMessage
            })

        });

        const data = await response.json();

        document.getElementById(loadingId).remove();

        // CHANGE BACKGROUND

        setWeatherBackground(data.response);

        // BOT RESPONSE

        chatBox.innerHTML += `
            <div class="message bot">
                <strong>🤖 Weather AI</strong><br><br>
                ${data.response}
            </div>
        `;

        chatBox.scrollTop = chatBox.scrollHeight;

    } catch (error) {

        document.getElementById(loadingId).remove();

        chatBox.innerHTML += `
            <div class="message bot">
                ❌ Error getting response
            </div>
        `;
    }
}