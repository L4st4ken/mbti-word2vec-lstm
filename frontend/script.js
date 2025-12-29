const predictBtn = document.getElementById("predictBtn");
const textInput = document.getElementById("textInput");
const resultDiv = document.getElementById("result");
const predictionsDiv = document.getElementById("predictions");

predictBtn.addEventListener("click", async () => {
  const text = textInput.value.trim();

  if (!text) {
    alert("Please enter some text.");
    return;
  }

  predictionsDiv.innerHTML = "Predicting...";
  resultDiv.classList.remove("hidden");

  try {
    const response = await fetch("http://127.0.0.1:8000/predict", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ text })
    });

    const data = await response.json();

    predictionsDiv.innerHTML = "";

    data.predictions.forEach(p => {
      const div = document.createElement("div");
      div.className = "mbti-block";
      div.innerHTML = `
        <strong>${p.label}</strong> (${Math.round(p.prob * 100)}%)
        <br>
        "${text}"
      `;
      predictionsDiv.appendChild(div);
    });

  } catch (err) {
    predictionsDiv.innerHTML = "Error connecting to backend.";
  }
});
