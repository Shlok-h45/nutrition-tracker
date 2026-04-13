# nutrition_tracker.py
# AI-based CDSS - Nutrition Tracking System

def calculate_bmi(weight, height_cm):
    height_m = height_cm / 100
    bmi = weight / (height_m ** 2)
    return round(bmi, 1)

def interpret_bmi(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 24.9:
        return "Normal"
    elif bmi < 29.9:
        return "Overweight"
    else:
        return "Obese"

def calculate_calories(weight, height, age, activity, goal):
    # Harris-Benedict BMR formula
    bmr = 10 * weight + 6.25 * height - 5 * age + 5
    
    multipliers = {
        "sedentary": 1.2,
        "light": 1.375,
        "moderate": 1.55,
        "active": 1.725
    }
    
    tdee = bmr * multipliers.get(activity, 1.2)
    
    if goal == "weight loss":
        return round(tdee - 500)
    elif goal == "muscle gain":
        return round(tdee + 300)
    else:
        return round(tdee)

def get_macros(calories, goal):
    if goal == "weight loss":
        protein = round((calories * 0.30) / 4)
        carbs   = round((calories * 0.40) / 4)
        fat     = round((calories * 0.30) / 9)
    elif goal == "muscle gain":
        protein = round((calories * 0.35) / 4)
        carbs   = round((calories * 0.45) / 4)
        fat     = round((calories * 0.20) / 9)
    else:
        protein = round((calories * 0.25) / 4)
        carbs   = round((calories * 0.50) / 4)
        fat     = round((calories * 0.25) / 9)
    return protein, carbs, fat

def check_sugar(sugar_level):
    if sugar_level < 70:
        return "Low (Hypoglycemia risk)"
    elif sugar_level <= 100:
        return "Normal"
    elif sugar_level <= 125:
        return "Pre-diabetic"
    else:
        return "High (Diabetic range)"