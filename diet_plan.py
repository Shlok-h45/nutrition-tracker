# diet_plan.py
# Simple rule-based meal planner

MEAL_PLANS = {
    "weight loss": {
        "breakfast": "Oats with skimmed milk + 1 boiled egg",
        "lunch":     "Brown rice + dal + salad",
        "dinner":    "Grilled chicken/paneer + vegetables",
        "snack":     "1 fruit + green tea"
    },
    "muscle gain": {
        "breakfast": "Eggs (3) + whole grain toast + banana",
        "lunch":     "Rice + rajma/chicken + curd",
        "dinner":    "Roti + paneer/fish + dal",
        "snack":     "Protein shake + nuts"
    },
    "maintain weight": {
        "breakfast": "Poha / upma + milk",
        "lunch":     "Rice or roti + sabzi + dal + curd",
        "dinner":    "Roti + sabzi + soup",
        "snack":     "Fruits or roasted chana"
    },
    "control sugar": {
        "breakfast": "Besan cheela + cucumber",
        "lunch":     "Bajra roti + methi sabzi + curd",
        "dinner":    "Soup + salad + grilled tofu/chicken",
        "snack":     "Nuts (almonds, walnuts)"
    }
}

def get_meal_plan(goal):
    return MEAL_PLANS.get(goal, MEAL_PLANS["maintain weight"])

def get_avoid_list(condition):
    avoid = {
        "diabetes":     ["Sugar", "White bread", "Sweets", "Fruit juice"],
        "hypertension": ["Salt", "Pickles", "Processed food", "Red meat"],
        "obesity":      ["Fried food", "Soda", "Sweets", "Fast food"],
        "anemia":       ["Tea/coffee with meals", "Excess dairy"],
        "none":         ["Excess junk food", "Sugary drinks"]
    }
    return avoid.get(condition, avoid["none"])