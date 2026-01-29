const API = "http://127.0.0.1:5000";

document.getElementById("askBtn").addEventListener("click", async () => {
  let askBtn = document.getElementById("askBtn");
  let question = document.getElementById("question").value.trim();
  let replyBox = document.getElementById("replyBox");
  let aiAnswer = document.getElementById("aiAnswer");

  if (!question) {
    alert("Please enter your question!");
    return;
  }

  askBtn.disabled = true;
  askBtn.innerText = "Thinking...";
  replyBox.style.display = "block";
  aiAnswer.innerHTML = "⏳ Generating reply...";

  try {
    let res = await fetch(API + "/ask-ai", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ question })
    });

    let data = await res.json();
    aiAnswer.innerHTML = data.answer.replace(/\n/g, "<br>");
  } catch {
    aiAnswer.innerHTML = "❌ Server unreachable!";
  }

  askBtn.disabled = false;
  askBtn.innerText = "Ask AI";
});
