const userInput = document.getElementById("userInput");
const sendBtn = document.getElementById("sendBtn");
const chatBox = document.getElementById("chatBox");
const themeToggle = document.getElementById("themeToggle");

// Theme toggle
themeToggle.addEventListener("click", () => {
  document.body.classList.toggle("theme-dark");
  themeToggle.textContent = document.body.classList.contains("theme-dark")
    ? "☀️"
    : "🌙";
});

// Send message on click or Enter
sendBtn.addEventListener("click", sendMessage);
userInput.addEventListener("keydown", (e) => {
  if (e.key === "Enter") sendMessage();
});

async function sendMessage() {
  const text = userInput.value.trim();
  if (!text) return;

  addMessage(text, "user");
  userInput.value = "";
  chatBox.scrollTop = chatBox.scrollHeight;

  try {
    const res = await fetch("/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message: text }),
    });

    if (!res.ok) throw new Error("Network response was not ok");

    const data = await res.json();
    addMessage(data.reply || "No response from server.", "bot");
  } catch (error) {
    addMessage("⚠️ Sorry — something went wrong. Please try again.", "bot");
    console.error("Chat error:", error);
  }
}

function addMessage(text, sender) {
  const msgDiv = document.createElement("div");
  msgDiv.classList.add(`${sender}-msg`);

  const msgText = document.createElement("div");
  msgText.classList.add("msg-text");
  msgText.textContent = text;

  msgDiv.appendChild(msgText);
  chatBox.appendChild(msgDiv);
  chatBox.scrollTop = chatBox.scrollHeight;
}
