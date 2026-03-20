from src.gui import start_gui
from src.database import init_db  # Import the initializer

if __name__ == "__main__":
    init_db()  # Run this first to make sure the file exists
    start_gui()