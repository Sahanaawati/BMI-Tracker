def calculate_bmi(weight, height, unit_type="Metric"):
    try:
        if height <= 0 or weight <= 0:
            return None, "Values must be greater than zero."
        
        if unit_type == "Metric":
            # Expects weight in kg, height in meters
            bmi = weight / (height ** 2)
        else:
            # Expects weight in lbs, height in inches
            bmi = (weight / (height ** 2)) * 703
            
        bmi = round(bmi, 2)
        
        if bmi < 18.5:
            category = "Underweight"
        elif 18.5 <= bmi < 25:
            category = "Normal weight"
        elif 25 <= bmi < 30:
            category = "Overweight"
        else:
            category = "Obese"
            
        return bmi, category
    except Exception as e:
        return None, str(e)

# --- NEW FUNCTION FOR TARGET WEIGHT ---
def get_target_weight(height, unit="Metric"):
    """
    Calculates the weight range for a 'Normal' BMI (18.5 - 24.9)
    based on the user's current height.
    """
    try:
        if unit == "Imperial":
            # Formula: Weight = (BMI * height^2) / 703
            min_w = (18.5 * (height ** 2)) / 703
            max_w = (24.9 * (height ** 2)) / 703
        else:
            # Formula: Weight = BMI * height^2
            min_w = 18.5 * (height ** 2)
            max_w = 24.9 * (height ** 2)
        
        return round(min_w, 1), round(max_w, 1)
    except:
        return 0, 0