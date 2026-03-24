async function sendToAgent() {
    const userInput = document.getElementById('userInput').value;
    const statusFlag = document.getElementById('statusFlag').checked;
    const responseBoard = document.getElementById('responseBoard');
    const syncBtn = document.getElementById('syncBtn');

    if (!userInput) return alert("Please enter some finance data.");

    // UI Loading State
    syncBtn.innerText = "Syncing...";
    syncBtn.disabled = true;

    try {
        const response = await fetch('http://127.0.0.1:8000/sync-data', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ 
                text: userInput, 
                status: statusFlag 
            })
        });

        const result = await response.json();

        // Create Response UI
        responseBoard.innerHTML = `
            <div class="response-card">
                <p style="color: #00c076; font-size: 0.8rem; margin: 0;">SOURCE: ${result.source}</p>
                <p><strong>Message:</strong> ${result.message || result.response}</p>
                ${result.agent_msg ? `<p style="font-style: italic; color: #848e9c;">Agent: ${result.agent_msg}</p>` : ''}
            </div>
        `;

    } catch (err) {
        responseBoard.innerHTML = `<div class="response-card" style="border-color: #f6465d;">Connection Error: Ensure backend is running.</div>`;
    } finally {
        syncBtn.innerText = "Execute Sync";
        syncBtn.disabled = false;
        document.getElementById('userInput').value = ""; // Clear input
    }
}