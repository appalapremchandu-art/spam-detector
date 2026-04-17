const samples = {
    win: "URGENT: You have been selected to win a FREE $1,000 Amazon Gift Card! Click here immediately to claim your prize before it expires today!",
    meeting: "Hi team, just a quick reminder that our weekly sync is scheduled for tomorrow at 10 AM. Please review the attached document beforehand. Thanks!",
    urgent: "Action Required: Your password expires in 24 hours. Verify your account by providing your backup credentials below to avoid lockout."
};

function loadSample(type) {
    const textarea = document.getElementById('emailInput');
    textarea.value = samples[type];
    textarea.style.backgroundColor = 'rgba(59, 130, 246, 0.1)';
    setTimeout(() => { textarea.style.backgroundColor = ''; }, 300);
}

function clearForm() {
    document.getElementById('emailInput').value = '';
    const card = document.getElementById('resultCard');
    card.classList.add('hidden');
    card.classList.remove('spam', 'ham');
}

function showError(message) {
    const card = document.getElementById('resultCard');
    card.classList.remove('hidden', 'spam', 'ham');
    document.getElementById('resultVerdict').textContent = '⚠️ Error';
    document.getElementById('confidenceValue').textContent = '';
    document.getElementById('confidenceFill').style.width = '0%';
    document.getElementById('resultDetails').textContent = message;
}

async function detectSpam() {
    const text = document.getElementById('emailInput').value;
    if (!text.trim()) {
        alert('Please paste an email first.');
        return;
    }

    const btn = document.getElementById('detectBtn');
    btn.textContent = 'Scanning...';
    btn.disabled = true;

    try {
        const response = await fetch('/predict', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ text })
        });

        let data;
        try {
            data = await response.json();
        } catch (_) {
            showError('Server returned an unexpected response. Check the Flask console.');
            return;
        }

        if (response.ok) {
            displayResult(data);
            fetchDashboardData();
        } else {
            showError(data.error || 'An error occurred during prediction.');
        }
    } catch (err) {
        console.error(err);
        showError('Could not reach the scanner API. Make sure Flask is running.');
    } finally {
        btn.textContent = 'Scan Email';
        btn.disabled = false;
    }
}

function displayResult(data) {
    const isSpam = data.result === 'spam';
    const card = document.getElementById('resultCard');

    card.classList.remove('hidden', 'spam', 'ham');
    card.classList.add(isSpam ? 'spam' : 'ham');

    document.getElementById('resultVerdict').textContent = isSpam ? '🛑 SPAM DETECTED' : '✅ SAFE MESSAGE';
    document.getElementById('confidenceValue').textContent = `${data.confidence}% confident`;

    const fill = document.getElementById('confidenceFill');
    fill.style.width = '0%';
    setTimeout(() => { fill.style.width = `${data.confidence}%`; }, 50);

    document.getElementById('resultDetails').textContent =
        `Spam: ${(data.proba_spam * 100).toFixed(1)}%  |  Ham: ${(data.proba_ham * 100).toFixed(1)}%`;
}

async function fetchDashboardData() {
    try {
        const resMetrics = await fetch('/metrics');
        if (resMetrics.ok) {
            const m = await resMetrics.json();
            document.getElementById('m-model').textContent = 'Naive Bayes';
            document.getElementById('m-dataset').textContent = m.dataset_size || '—';
            document.getElementById('m-spam').textContent = m.spam_detected ?? '0';
            document.getElementById('m-ham').textContent = m.ham_detected ?? '0';
        }

        const resLogs = await fetch('/logs');
        if (resLogs.ok) {
            const logs = await resLogs.json();
            const feed = document.getElementById('logsFeed');
            if (!logs.length) {
                feed.innerHTML = '<div class="log-placeholder">No classifications yet.</div>';
            } else {
                feed.innerHTML = '';
                logs.forEach(log => {
                    const el = document.createElement('div');
                    el.className = `log-item ${log.prediction}`;
                    const time = new Date(log.timestamp).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
                    el.innerHTML = `
                        <div class="log-text">${log.text || 'Empty'}</div>
                        <div style="text-align:right;flex-shrink:0">
                            <span style="opacity:0.5;font-size:0.75rem">${time}</span><br>
                            <strong>${Number(log.confidence).toFixed(1)}%</strong>
                        </div>`;
                    feed.appendChild(el);
                });
            }
        }
    } catch (err) {
        console.warn('Telemetry offline:', err);
    }
}

// Keyboard shortcut: Ctrl+Enter to scan
document.addEventListener('keydown', e => {
    if (e.ctrlKey && e.key === 'Enter') detectSpam();
});

window.onload = () => {
    fetchDashboardData();
    setInterval(fetchDashboardData, 5000);
};
