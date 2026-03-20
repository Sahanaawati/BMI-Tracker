import sqlite3
import csv
import os
from datetime import datetime

# Ensure the data folder exists
DB_PATH = os.path.join("data", "bmi_history.db")

def init_db():
    """Creates the database and table with the NAME column."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            name TEXT,        -- Added this column
            weight REAL,
            height REAL,
            bmi REAL,
            category TEXT
        )
    ''')
    conn.commit()
    conn.close()

def save_result(name, weight, height, bmi, category):
    """Saves a single BMI calculation including the user's name."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    date_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute('''
        INSERT INTO history (date, name, weight, height, bmi, category)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (date_str, name, weight, height, bmi, category))
    conn.commit()
    conn.close()

def get_history():
    """Retrieves all past records."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM history ORDER BY date DESC")
    rows = cursor.fetchall()
    conn.close()
    return rows

def export_to_csv():
    """Fetches all records from the DB and saves them to a CSV file."""
    records = get_history()
    filename = "bmi_export.csv"
    
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        # Updated header to include Name
        writer.writerow(["ID", "Date", "Name", "Weight", "Height", "BMI", "Category"])
        writer.writerows(records)
        
    return filename