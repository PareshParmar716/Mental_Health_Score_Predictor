
const form = document.getElementById("predictionForm");
const API_BASE = "http://127.0.0.1:2200";
const predictBtn = document.getElementById("predictBtn");
const loading = document.getElementById("loading");
const result = document.getElementById("result");
const error = document.getElementById("error");
const predictionValue = document.getElementById("predictionValue");


form.addEventListener("submit", async function (event) {

    event.preventDefault();

    result.classList.add("hidden");
    error.classList.add("hidden");
    loading.classList.remove("hidden");

    predictBtn.disabled = true;
    predictBtn.textContent = "Predicting...";

    const formData = new FormData(form);

    const data = {
        Age: Number(formData.get("Age")),
        Gender: formData.get("Gender"),
        Country: formData.get("Country"),
        Academic_Level: formData.get("Academic_Level"),
        Most_Used_Platform: formData.get("Most_Used_Platform"),
        Purpose_Of_Use: formData.get("Purpose_Of_Use"),
        Avg_Daily_Usage_Hours: Number(formData.get("Avg_Daily_Usage_Hours")),
        Daily_Unlocks: Number(formData.get("Daily_Unlocks")),
        Study_Hours: Number(formData.get("Study_Hours")),
        Physical_Activity_Hours: Number(formData.get("Physical_Activity_Hours")),
        Sleep_Hours_Per_Night: Number(formData.get("Sleep_Hours_Per_Night")),
        Stress_Level: formData.get("Stress_Level")
    };

    try {

        const response = await fetch("/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        const responseData = await response.json();

        if (!response.ok) {
            throw new Error(
                typeof responseData.detail === "string"
                    ? responseData.detail
                    : JSON.stringify(responseData.detail || responseData)
            );
        }

        predictionValue.textContent =
            Number(responseData.prediction).toFixed(2);

        result.classList.remove("hidden");

    } catch (err) {

        error.textContent = "Prediction failed: " + err.message;
        error.classList.remove("hidden");

    } finally {

        loading.classList.add("hidden");

        predictBtn.disabled = false;
        predictBtn.textContent = "Predict My Score →";
    }

});
