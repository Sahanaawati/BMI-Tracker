# 📊 Pro BMI Tracker & Analytics

A modern, high-performance desktop application built with Python and CustomTkinter. This tool allows users to calculate their BMI, track their weight history over time, and visualize their health journey with interactive graphs.

## ✨ Key Features
* **Smart Calculation**: Automatically detects if height is entered in meters (1.70) or centimeters (170).
* **Dynamic UI**: The interface changes color (Green, Yellow, Red) based on your BMI category.
* **Data Persistence**: Uses an SQLite database to remember your entries—even after you close the app.
* **Visual Analytics**: View your weight progress over time with built-in Matplotlib charts.
* **CSV Export**: Export your data to Excel-compatible files for your doctor or personal records.
* **Dark Mode**: A sleek, professional aesthetic out of the box.

## 🚀 Installation

### 1. Clone or Download
Ensure you have the following folder structure:
```text
/BMI Calculator
  /src
    gui.py, database.py, calculator.py, utils.py
  main.py
  requirements.txt