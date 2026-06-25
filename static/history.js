document.addEventListener("DOMContentLoaded", () => {
    document.querySelectorAll(".delete-btn").forEach((btn) => {
        btn.addEventListener("click", async () => {
            const id = btn.dataset.id;
            if (!confirm("Delete this entry?")) return;

            try {
                const response = await fetch(`/history/delete/${id}`, { method: "POST" });
                if (response.ok) {
                    const row = document.getElementById(`row-${id}`);
                    if (row) row.remove();
                } else {
                    alert("Could not delete this entry. Please try again.");
                }
            } catch (err) {
                alert("Could not reach the server.");
            }
        });
    });
});
