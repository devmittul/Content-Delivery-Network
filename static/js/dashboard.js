const requestForm = document.getElementById("requestForm");
const result = document.getElementById("result");
const history = document.getElementById("history");

const totalRequests = document.getElementById("totalRequests");
const cacheHits = document.getElementById("cacheHits");
const cacheMisses = document.getElementById("cacheMisses");
const hitRatio = document.getElementById("hitRatio");






requestForm.addEventListener("submit", async (event) => {

    event.preventDefault();

    const location = document.getElementById("location").value;
    const contentId = document.getElementById("content").value;

    try {
        const response = await fetch("/api/request", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                location: location,
                content_id: contentId
            })
        });

        const data = await response.json();

        if (!response.ok) {
            result.textContent = data.error;
            return;
        }

        displayResult(data);
        addHistory(data);
        loadMetrics();

    } catch (error) {
        result.textContent = "Unable to connect to the server.";
    }

});






function displayResult(data) {

    const cacheStatus = data.cache_hit ? "HIT" : "MISS";
    const cacheClass = data.cache_hit ? "hit" : "miss";

    result.innerHTML = `
        <div class="result-item">
            Edge Server: <b>${data.edge}</b>
        </div>

        <div class="result-item">
            Cache: <span class="${cacheClass}">${cacheStatus}</span>
        </div>

        <div class="result-item">
            Content: ${data.content}
        </div>

        <div class="result-item">
            Simulated Latency:
            ${data.simulated_latency_ms.toFixed(2)} ms
        </div>

        <div class="result-item">
            Response Time:
            ${data.response_time_ms.toFixed(2)} ms
        </div>
    `;

}





async function loadMetrics() {

    const response = await fetch("/api/metrics");
    const data = await response.json();

    totalRequests.textContent = data.total_requests;
    cacheHits.textContent = data.cache_hits;
    cacheMisses.textContent = data.cache_misses;
    hitRatio.textContent = data.hit_ratio.toFixed(2) + "%";

}







async function loadEdges() {

    const response = await fetch("/api/edges");
    const edges = await response.json();

    const container = document.getElementById("edges");

    container.innerHTML = "";

    for (const [name, healthy] of Object.entries(edges)) {

        const buttonClass = healthy ? "btn-success" : "btn-danger";
        const status = healthy ? "Online" : "Offline";

        container.innerHTML += `
            <div class="edge-row">

                <span class="edge-name">${name}</span>

                <button
                    class="btn ${buttonClass}"
                    onclick="toggleEdge('${name}', ${healthy})"
                >
                    ${status}
                </button>

            </div>
        `;

    }

}





async function toggleEdge(name, currentStatus) {

    await fetch(`/api/edges/${name}`, {
        method: "PATCH",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            healthy: !currentStatus
        })
    });

    loadEdges();

}





function addHistory(data) {

    const row = document.createElement("tr");

    row.innerHTML = `
        <td>${data.user_location.replaceAll("_", " ")}</td>
        <td>${data.content}</td>
        <td>${data.cache_hit ? "HIT" : "MISS"}</td>
        <td>${data.edge}</td>
        <td>${data.simulated_latency_ms.toFixed(2)} ms</td>
        <td>${data.response_time_ms.toFixed(2)} ms</td>
    `;

    history.prepend(row);

}



document
    .getElementById("resetAll")
    .addEventListener("click", async () => {

        const confirmed = confirm(
            "This will clear all caches, metrics and request history. Continue?"
        );

        if (!confirmed) {
            return;
        }

        try {

            const response = await fetch("/api/reset", {
                method: "POST"
            });

            if (!response.ok) {
                throw new Error("Reset failed");
            }

            history.innerHTML = "";

            result.textContent =
                "CDN reset successfully.";

            await loadMetrics();
            await loadEdges();

        } catch (error) {

            result.textContent =
                "Unable to reset CDN.";

        }

    });



    

loadMetrics();
loadEdges();