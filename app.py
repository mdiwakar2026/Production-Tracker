import os
import webbrowser
from threading import Timer
import pandas as pd
from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from dateutil import parser, tz
from datetime import datetime

app = Flask(__name__)
# Enable CORS so the local index.html can talk to this server
CORS(app)

# Log file lives next to app.py, whichever folder the app is started from
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
EXCEL_FILE = os.path.join(BASE_DIR, 'Credit_Tracker_Logs.xlsx')
PORT = int(os.environ.get('PORT', 5000))

def init_excel():
    """Create the Excel file with headers if it doesn't already exist."""
    if not os.path.exists(EXCEL_FILE):
        df = pd.DataFrame(columns=[
            'Date',
            'Start Time', 
            'End Time', 
            'Duration (Seconds)', 
            'Comment'
        ])
        df.to_excel(EXCEL_FILE, index=False)
        print(f"Initialized new Excel storage at {EXCEL_FILE}")

@app.route('/')
def home():
    """Serves the front-end user interface."""
    return render_template('index.html')

@app.route('/api/log', methods=['POST'])
def log_activity():
    """Receives JSON from frontend and appends to excel."""
    data = request.json
    if not data:
        return jsonify({"error": "No data provided"}), 400
    
    start_time_iso = data.get('startTime')
    end_time_iso = data.get('endTime')
    duration = data.get('durationSeconds')
    comment = data.get('comment')

    local_zone = tz.tzlocal()
    try:
        # Convert the raw ISO timestamp from javascript immediately into the local timezone
        start_dt = parser.parse(start_time_iso).astimezone(local_zone)
        end_dt = parser.parse(end_time_iso).astimezone(local_zone)
    except Exception as e:
        print("Date parse error:", e)
        start_dt = datetime.now()
        end_dt = datetime.now()

    # Split and format the date and time beautifully
    date_str = start_dt.strftime("%Y-%m-%d")
    start_str = start_dt.strftime("%I:%M:%S %p")
    end_str = end_dt.strftime("%I:%M:%S %p")

    # Create a new row of data matching the new clean columns
    new_row = {
        'Date': date_str,
        'Start Time': start_str,
        'End Time': end_str,
        'Duration (Seconds)': duration,
        'Comment': comment
    }

    try:
        # Load existing, append, and save
        df = pd.read_excel(EXCEL_FILE)
        new_df = pd.DataFrame([new_row])
        df = pd.concat([df, new_df], ignore_index=True)
        df.to_excel(EXCEL_FILE, index=False)
        
        print(f"[{date_str}] Appended log for {duration} seconds. Comment: {comment}")
        return jsonify({"message": "Successfully logged to Excel"}), 200
        
    except Exception as e:
        print(f"Error saving to Excel: {e}")
        return jsonify({"error": str(e)}), 500

def open_browser():
    """Automatically opens the default web browser precisely connected to the app."""
    webbrowser.open_new(f'http://127.0.0.1:{PORT}/')

if __name__ == '__main__':
    # Initialize the excel file if it doesn't exist
    init_excel()
    print(f"\n==============================================")
    print(f"Starting Credit Risk Management Tracker")
    print(f"Ready to save logs to {EXCEL_FILE}")
    print(f"Popping open your browser connected to Excel...")
    print(f"==============================================\n")
    
    # Automatically launch your web browser shortly after initializing 
    Timer(1.5, open_browser).start()
    
    # Run application (Disable debug to prevent duplicate browser openings)
    app.run(host='127.0.0.1', port=PORT, debug=False)
