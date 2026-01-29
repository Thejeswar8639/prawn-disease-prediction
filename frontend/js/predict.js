console.log("pedict.js is loaded");
const API = "http://127.0.0.1:5000";

document.getElementById("predictBtn").addEventListener("click", async function() {

    if (!image.files[0]) {
        alert("Please upload an image!");
        return;
    }

    let formData = new FormData();
    formData.append("image", image.files[0]);

    let response = await fetch("http://127.0.0.1:5000/predict-image", {
        method: "POST",
        body: formData,
    });

    let data = await response.json();

    document.getElementById("output").style.display = "block";
    document.getElementById("disease").innerText = data.prediction;
    document.getElementById("status").innerText = "Confidence: " + data.confidence + "%";
    document.getElementById("recommendation").innerText =
        "Use Aqua AI assistant for treatment advice.";
});

