document.addEventListener("DOMContentLoaded", () => {
    const form = document.getElementById("analyze-form");
    const textarea = document.getElementById("message");
    const charCount = document.getElementById("char-count");
    const clearBtn = document.getElementById("clear-btn");
    const submitBtn = document.getElementById("submit-btn");
    const errorBox = document.getElementById("error-box");
    const results = document.getElementById("results");

    const emojiEl = document.getElementById("result-emoji");
    const badge = document.getElementById("result-badge");
    const fill = document.getElementById("confidence-fill");
    const confidenceText = document.getElementById("confidence-text");

    textarea.addEventListener("input", () => {
        charCount.textContent = `${textarea.value.length} / 1000`;
    });

    clearBtn.addEventListener("click", () => {
        textarea.value = "";
        charCount.textContent = "0 / 1000";
        results.classList.add("hidden");
        errorBox.classList.add("hidden");
        textarea.focus();
    });

    function showError(msg) {
        errorBox.textContent = msg;
        errorBox.classList.remove("hidden");
        results.classList.add("hidden");
    }

    function colorFor(label) {
        if (label === "Positive") return "badge-green";
        if (label === "Negative") return "badge-red";
        return "badge-gray";
    }

    form.addEventListener("submit", async (e) => {
        e.preventDefault();
        errorBox.classList.add("hidden");

        const message = textarea.value.trim();
        if (!message) {
            showError("Please enter a message before analyzing.");
            return;
        }

        submitBtn.disabled = true;
        submitBtn.textContent = "Analyzing...";

        try {
            const response = await fetch("/predict", {
                method: "POST",
                headers: { "Content-Type": "application/x-www-form-urlencoded" },
                body: "message=" + encodeURIComponent(message),
            });
            const data = await response.json();

            if (!response.ok) {
                showError(data.error || "Something went wrong. Please try again.");
                return;
            }

            emojiEl.textContent = data.emoji;
            badge.textContent = data.label;
            badge.className = "badge " + colorFor(data.label);
            fill.style.width = data.confidence + "%";
            confidenceText.textContent = data.confidence + "% confidence";

            results.classList.remove("hidden");

        } catch (err) {
            showError("Could not reach the server. Please try again.");
        } finally {
            submitBtn.disabled = false;
            submitBtn.textContent = "Analyze Mood";
        }
    });
});
