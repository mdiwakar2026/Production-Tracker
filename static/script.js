const liveClock = document.getElementById('live-clock');
const timeDisplay = document.getElementById('elapsed-time');
const toggleBtn = document.getElementById('toggle-btn');
const btnText = toggleBtn.querySelector('.btn-text');
const statusDot = document.getElementById('status-dot');
const statusText = document.getElementById('status-text');
const taskComment = document.getElementById('task-comment');
const logOutput = document.getElementById('log-output');
const logStart = document.getElementById('log-start');
const logEnd = document.getElementById('log-end');

let timerInterval = null;
let startTime = null;
let elapsedSeconds = 0;
let isRunning = false;
let startDateTime = null;

function updateClock() {
    const now = new Date();
    liveClock.textContent = now.toLocaleTimeString('en-US', { hour12: false });
}
setInterval(updateClock, 1000);
updateClock();

function formatTime(totalSeconds) {
    const hours = Math.floor(totalSeconds / 3600);
    const minutes = Math.floor((totalSeconds % 3600) / 60);
    const seconds = totalSeconds % 60;
    
    return [hours, minutes, seconds]
        .map(v => v < 10 ? "0" + v : v)
        .join(":");
}

function startTimer() {
    isRunning = true;
    startDateTime = new Date();
    startTime = Date.now() - (elapsedSeconds * 1000);
    
    timerInterval = setInterval(() => {
        elapsedSeconds = Math.floor((Date.now() - startTime) / 1000);
        timeDisplay.textContent = formatTime(elapsedSeconds);
    }, 1000);

    toggleBtn.classList.remove('start-btn');
    toggleBtn.classList.add('stop-btn');
    btnText.textContent = 'Stop Timer';
    statusDot.classList.add('active');
    statusText.textContent = 'Recording';
    logOutput.classList.add('hidden');
}

function stopTimer() {
    isRunning = false;
    clearInterval(timerInterval);
    const stopDateTime = new Date();
    
    // Create record JSON object
    const record = {
        startTime: startDateTime.toISOString(),
        endTime: stopDateTime.toISOString(),
        durationSeconds: elapsedSeconds,
        comment: taskComment.value
    };
    
    // Send data to the local Python API endpoint
    fetch('/api/log', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(record)
    })
    .then(response => response.json())
    .then(data => console.log('Successfully saved to Excel:', data))
    .catch((error) => console.error('Error saving to Excel:', error));

    // Display the saved status
    logStart.textContent = startDateTime.toLocaleString();
    logEnd.textContent = stopDateTime.toLocaleString();
    logOutput.classList.remove('hidden');

    // UI Reset
    toggleBtn.classList.remove('stop-btn');
    toggleBtn.classList.add('start-btn');
    btnText.textContent = 'Start New Task';
    statusDot.classList.remove('active');
    statusText.textContent = 'Completed';
    
    // Clear comment box to signal successful submission
    taskComment.value = "";
    elapsedSeconds = 0;
}

toggleBtn.addEventListener('click', () => {
    if (!isRunning) {
        startTimer();
    } else {
        stopTimer();
    }
});
