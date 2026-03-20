import csv
import os
from datetime import datetime
from src.database import get_history

def export_to_csv():
    # Get the user's Desktop path automatically
    desktop = os.path.join(os.path.join(os.environ['USERPROFILE']), 'Desktop')
    filename = f"BMI_Report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    file_path = os.path.join(desktop, filename)
    
    # Get all records from the database
    data = get_history()
    
    # Write to the CSV file
    with open(file_path, mode='w', newline='') as file:
        writer = csv.writer(file)
        # Write the Header row
        writer.writerow(["ID", "Date", "Name", "Weight", "Height", "BMI", "Category"])
        # Write the Data rows
        writer.writerows(data)
        
    return file_path