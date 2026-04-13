# main.py
# AI-based CDSS: Nutrition Tracking System
# Run this file to use the system

from nutrition_tracker import (
    calculate_bmi, interpret_bmi,
    calculate_calories, get_macros, check_sugar
)
from diet_plan import get_meal_plan, get_avoid_list

def run():
    print("=" * 45)
    print("   AI Nutrition Tracking System (CDSS)")
    print("=" * 45)

    name      = input("Name: ")
    age       = int(input("Age (years): "))
    weight    = float(input("Weight (kg): "))
    height    = float(input("Height (cm): "))
    sugar     = float(input("Fasting Blood Sugar (mg/dL): "))
    calories  = int(input("Current Daily Calorie Intake (kcal): "))

    print("\nActivity Level: 1-sedentary  2-light  3-moderate  4-active")
    act_map  = {"1":"sedentary","2":"light","3":"moderate","4":"active"}
    activity = act_map.get(input("Choose (1-4): "), "sedentary")

    print("\nGoal: 1-weight loss  2-muscle gain  3-maintain  4-control sugar")
    goal_map = {"1":"weight loss","2":"muscle gain","3":"maintain weight","4":"control sugar"}
    goal     = goal_map.get(input("Choose (1-4): "), "maintain weight")

    print("\nCondition: 1-none  2-diabetes  3-hypertension  4-obesity  5-anemia")
    cond_map  = {"1":"none","2":"diabetes","3":"hypertension","4":"obesity","5":"anemia"}
    condition = cond_map.get(input("Choose (1-5): "), "none")

    # Calculate
    bmi       = calculate_bmi(weight, height)
    bmi_cat   = interpret_bmi(bmi)
    rec_cal   = calculate_calories(weight, height, age, activity, goal)
    protein, carbs, fat = get_macros(rec_cal, goal)
    sugar_status = check_sugar(sugar)
    meals     = get_meal_plan(goal)
    avoid     = get_avoid_list(condition)

    # Output
    print(f"\n{'='*45}")
    print(f"  Nutrition Report for {name}")
    print(f"{'='*45}")
    print(f"BMI          : {bmi} ({bmi_cat})")
    print(f"Sugar Status : {sugar_status}")
    print(f"\nRecommended Calories : {rec_cal} kcal/day")
    print(f"  Protein : {protein}g | Carbs : {carbs}g | Fat : {fat}g")

    print(f"\n--- Meal Plan ({goal}) ---")
    print(f"Breakfast : {meals['breakfast']}")
    print(f"Lunch     : {meals['lunch']}")
    print(f"Dinner    : {meals['dinner']}")
    print(f"Snack     : {meals['snack']}")

    print(f"\n--- Foods to Avoid ({condition}) ---")
    print(", ".join(avoid))
    print("=" * 45)

if __name__ == "__main__":
    run()