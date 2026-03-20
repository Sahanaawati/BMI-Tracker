import customtkinter as ctk
import matplotlib.pyplot as plt
from tkinter import messagebox, ttk
import tkinter as tk

# Internal Project Imports
from src.calculator import calculate_bmi, get_target_weight
from src.database import save_result, get_history
from src.utils import export_to_csv  # <--- Moved this to utils for better organization

# Appearance Settings
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue") 

class BmiAppModern(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Window Setup
        self.title("Pro BMI Tracker")
        self.geometry("500x850") # Slightly taller to fit the target advice
        self.configure(fg_color="#121212")

        # --- 1. THE MAIN BACKGROUND CONTAINER ---
        self.main_container = ctk.CTkFrame(self, corner_radius=20, fg_color="#1e1e1e", border_width=1, border_color="#333333")
        self.main_container.pack(pady=30, padx=30, fill="both", expand=True)

        # Header
        self.header = ctk.CTkLabel(self.main_container, text="BMI Dashboard", font=("Segoe UI", 28, "bold"), text_color="#4CAF50")
        self.header.pack(pady=(20, 10))

        # --- 2. THE RESULT CARD (Defined once, at the top for visibility) ---
        self.res_card = ctk.CTkFrame(self.main_container, corner_radius=15, fg_color="#252525")
        self.res_card.pack(pady=15, padx=30, fill="x")

        self.result_label = ctk.CTkLabel(self.res_card, text="--", font=("Segoe UI", 40, "bold"))
        self.result_label.pack(pady=(10, 0))

        self.category_label = ctk.CTkLabel(self.res_card, text="READY", font=("Segoe UI", 16))
        self.category_label.pack(pady=(0, 5))

        # This is where your Weight Goal/Advice will appear
        self.target_label = ctk.CTkLabel(self.res_card, text="", font=("Segoe UI", 13, "italic"), text_color="#aaaaaa")
        self.target_label.pack(pady=(0, 10))
        
        # --- 3. INPUT SECTION ---
        self.input_frame = ctk.CTkFrame(self.main_container, fg_color="transparent")
        self.input_frame.pack(pady=10, padx=20, fill="x")

        # Name Field
        ctk.CTkLabel(self.input_frame, text="User Name", font=("Segoe UI", 12)).pack(anchor="w", padx=35)
        self.name_entry = ctk.CTkEntry(self.input_frame, placeholder_text="Enter name...", width=300, height=35, corner_radius=10)
        self.name_entry.insert(0, "Guest")
        self.name_entry.pack(pady=(0, 15))

        # Unit Toggle
        self.unit_toggle = ctk.CTkSegmentedButton(self.input_frame, values=["Metric (kg/m)", "Imperial (lb/in)"], 
                                                 command=self.update_unit_labels, corner_radius=10, height=35)
        self.unit_toggle.set("Metric (kg/m)")
        self.unit_toggle.pack(pady=10, padx=35, fill="x")

        # Weight Input
        self.weight_label_str = tk.StringVar(value="Weight (kg)")
        ctk.CTkLabel(self.input_frame, textvariable=self.weight_label_str, font=("Segoe UI", 12)).pack(anchor="w", padx=35)
        self.weight_entry = ctk.CTkEntry(self.input_frame, placeholder_text="0.0", width=300, height=35, corner_radius=10)
        self.weight_entry.pack(pady=(0, 15))

        # Height Input
        self.height_label_str = tk.StringVar(value="Height (m)")
        ctk.CTkLabel(self.input_frame, textvariable=self.height_label_str, font=("Segoe UI", 12)).pack(anchor="w", padx=35)
        self.height_entry = ctk.CTkEntry(self.input_frame, placeholder_text="0.0", width=300, height=35, corner_radius=10)
        self.height_entry.pack(pady=(0, 20))

        # --- 4. ACTION BUTTONS ---
        self.calc_button = ctk.CTkButton(self.main_container, text="CALCULATE BMI", command=self.on_calculate, 
                                        height=50, corner_radius=12, fg_color="#4CAF50", hover_color="#45a049", 
                                        font=("Segoe UI", 16, "bold"))
        self.calc_button.pack(pady=10, padx=35, fill="x")

        # History & Analytics Row
        self.sub_button_frame = ctk.CTkFrame(self.main_container, fg_color="transparent")
        self.sub_button_frame.pack(pady=10, padx=35, fill="x")

        self.history_button = ctk.CTkButton(self.sub_button_frame, text="History", command=self.show_history, 
                                            width=100, height=35, corner_radius=8, fg_color="#333333")
        self.history_button.pack(side="left", expand=True, padx=5)

        self.trend_button = ctk.CTkButton(self.sub_button_frame, text="Analytics", command=self.show_trend, 
                                           width=100, height=35, corner_radius=8, fg_color="#333333")
        self.trend_button.pack(side="left", expand=True, padx=5)

        # --- 5. FOOTER ---
        self.export_btn = ctk.CTkButton(self.main_container, text="📥 Export Data to CSV", command=self.on_export, 
                                        fg_color="transparent", text_color="#3498db", hover_color="#222222")
        self.export_btn.pack(side="bottom", pady=15)

        # Icon set
        self.after(200, lambda: self.iconbitmap("app_icon.ico"))

    # --- Unit Update Logic ---
    def update_unit_labels(self, val):
        if "Metric" in val:
            self.weight_label_str.set("Weight (kg)")
            self.height_label_str.set("Height (m)")
        else:
            self.weight_label_str.set("Weight (lb)")
            self.height_label_str.set("Height (in)")

    # --- Logic Functions ---
    def update_unit_labels(self, val):
        if "Metric" in val:
            self.weight_label_str.set("Weight (kg)")
            self.height_label_str.set("Height (m)")
        else:
            self.weight_label_str.set("Weight (lb)")
            self.height_label_str.set("Height (in)")

    def on_calculate(self):
        try:
            # 1. Reset the UI state to "processing"
            self.result_label.configure(text="--", text_color="white")
            self.category_label.configure(text="Calculating...", text_color="gray")
            self.res_card.configure(fg_color="#252525")

            # 2. Get Input Values
            name = self.name_entry.get().strip()
            w_val = self.weight_entry.get()
            h_val = self.height_entry.get()

            # 3. Validation: Check if fields are empty
            if not name:
                self.result_label.configure(text="!!", text_color="#e74c3c")
                self.category_label.configure(text="Enter a Name", text_color="#e74c3c")
                return

            if not w_val or not h_val:
                self.result_label.configure(text="!!", text_color="#e74c3c")
                self.category_label.configure(text="Missing Values", text_color="#e74c3c")
                return

            # 4. Convert inputs to numbers
            w, h = float(w_val), float(h_val)
            unit = "Metric" if "Metric" in self.unit_toggle.get() else "Imperial"
            
            # --- 5. THE SMART HEIGHT FIX (CRITICAL: Must happen BEFORE calculation) ---
            # If user enters 170 instead of 1.70 in Metric mode, we fix it automatically.
            if "Metric" in unit and h > 3.0:
                h = h / 100 
            # -------------------------------------------------------------------------

            # 6. Perform Calculation using the "Fixed" height
            bmi, cat = calculate_bmi(w, h, unit)

            # --- START OF TARGET WEIGHT BLOCK ---
            from src.calculator import get_target_weight
            min_target, max_target = get_target_weight(h, unit)
            
            unit_text = "kg" if unit == "Metric" else "lbs"
            
            if cat == "Normal weight":
                advice = "Great! You are in the healthy range."
            elif bmi < 18.5:
                diff = round(min_target - w, 1)
                advice = f"Goal: Gain {diff} {unit_text} for healthy range."
            else:
                diff = round(w - max_target, 1)
                advice = f"Goal: Lose {diff} {unit_text} for healthy range."
            
            # Update the advice label (make sure this label exists in your __init__)
            if hasattr(self, 'target_label'):
                self.target_label.configure(text=advice, text_color="white")
            # --- END OF TARGET WEIGHT BLOCK ---
            
            if bmi:
                # Determine Color based on health category
                colors = {"Underweight": "#3498db", "Normal weight": "#2ecc71", 
                          "Overweight": "#f1c40f", "Obese": "#e74c3c"}
                res_color = colors.get(cat, "#252525")
                
                # 7. Update Result Card Appearance (Reactive UI)
                self.res_card.configure(fg_color=res_color)
                self.result_label.configure(text=str(bmi), text_color="white")
                self.category_label.configure(text=cat.upper(), text_color="white")
                
                # 8. Save the fixed data to the Database
                save_result(name, w, h, bmi, cat)
            else:
                # Handle calculation errors (like height being 0)
                self.result_label.configure(text="Error", text_color="#e74c3c")
                self.category_label.configure(text=cat, text_color="#e74c3c")

        except ValueError:
            # Handle non-numeric input (e.g., typing "abc")
            self.result_label.configure(text="!!", text_color="#e74c3c")
            self.category_label.configure(text="Invalid Numbers", text_color="#e74c3c")
            self.res_card.configure(fg_color="#252525")
            
    def on_export(self):
        try:
            file_path = export_to_csv()
            messagebox.showinfo("Export Success", f"File saved as: {file_path}")
        except PermissionError:
            messagebox.showerror("Export Error", 
                "The CSV file is currently open in another program (like Excel).\n\nPlease close it and try again!")
        except Exception as e:
            messagebox.showerror("Export Error", f"Could not export data: {e}")

    def show_history(self):
        win = ctk.CTkToplevel(self)
        win.title("History")
        win.geometry("650x400")
        cols = ("Date", "Name", "Weight", "Height", "BMI", "Category")
        tree = ttk.Treeview(win, columns=cols, show="headings")
        for c in cols:
            tree.heading(c, text=c)
            tree.column(c, width=100, anchor="center")
        for r in get_history():
            tree.insert("", "end", values=r[1:])
        tree.pack(expand=True, fill="both", padx=20, pady=20)

    def show_trend(self):
        recs = get_history()
        if not recs:
            messagebox.showinfo("No Data", "Add entries first!")
            return
        dates = [r[1].split()[0] for r in reversed(recs)]
        bmis = [r[5] for r in reversed(recs)]
        plt.figure(figsize=(7, 4), facecolor="#1e1e1e")
        ax = plt.axes()
        ax.set_facecolor("#1e1e1e")
        ax.tick_params(colors="white")
        plt.plot(dates, bmis, marker='o', color="#4CAF50", linewidth=2)
        plt.title("BMI Progress", color="white")
        plt.grid(True, color="#333333")
        plt.show()

def start_gui():
    app = BmiAppModern()
    app.mainloop()