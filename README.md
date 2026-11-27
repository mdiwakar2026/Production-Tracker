# Production Tracker

A small local web app for timing work sessions. Start the timer, type what you're working on, stop the timer, and the session is saved as a row in an Excel file.

## Run it (Windows)

1. Install [Python 3.10+](https://www.python.org/downloads/) and tick **Add python.exe to PATH** during setup.
2. Double-click **`Start_Tracker.bat`**.
   - The first run creates a private Python environment (`.venv`) and installs the packages. This needs internet.
   - Your browser then opens **http://127.0.0.1:5000**.
3. Keep the black window open while you use the tracker. Close it to stop.

**Other systems or developers:**

```bash
pip install -r requirements.txt
python app.py            # set PORT=5050 to use another port
```

## Where the data goes

Each finished session is appended to **`Credit_Tracker_Logs.xlsx`** next to `app.py`, with these columns:

| Date | Start Time | End Time | Duration (Seconds) | Comment |
|---|---|---|---|---|

The file is created automatically on first run. It is git-ignored, so your own logs never get pushed.

## Project layout

```
app.py              Flask server: serves the page and saves logs to Excel
templates/index.html
static/script.js    timer, live clock, sends each session to /api/log
static/style.css
Start_Tracker.bat   one-click start (sets itself up on first run)
```
