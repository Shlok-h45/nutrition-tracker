import os
from flask import Flask, request, jsonify, render_template_string
from nutrition_tracker import calculate_bmi, interpret_bmi, calculate_calories, get_macros, check_sugar
from diet_plan import get_meal_plan, get_avoid_list

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head><title>Nutrition Tracker CDSS</title>
<style>
  body { font-family: Arial, sans-serif; max-width: 600px; margin: 40px auto; padding: 20px; }
  input, select { width: 100%; padding: 8px; margin: 6px 0 14px; border: 1px solid #ccc; border-radius: 6px; }
  button { background: #2563eb; color: white; padding: 10px 20px; border: none; border-radius: 6px; cursor: pointer; font-size: 15px; }
  #result { margin-top: 20px; background: #f0fdf4; border: 1px solid #bbf7d0; border-radius: 8px; padding: 16px; white-space: pre-wrap; }
</style></head>
<body>
<h2>AI Nutrition Tracking System</h2>
<label>Weight (kg)</label><input id="w" type="number" placeholder="70">
<label>Height (cm)</label><input id="h" type="number" placeholder="170">
<label>Age</label><input id="a" type="number" placeholder="25">
<label>Blood Sugar (mg/dL)</label><input id="s" type="number" placeholder="90">
<label>Activity</label>
<select id="act"><option value="sedentary">Sedentary</option><option value="light">Light</option><option value="moderate">Moderate</option><option value="active">Active</option></select>
<label>Goal</label>
<select id="goal"><option value="weight loss">Weight Loss</option><option value="muscle gain">Muscle Gain</option><option value="maintain weight">Maintain</option><option value="control sugar">Control Sugar</option></select>
<label>Condition</label>
<select id="cond"><option value="none">None</option><option value="diabetes">Diabetes</option><option value="hypertension">Hypertension</option><option value="obesity">Obesity</option></select>
<br><button onclick="submit()">Get Diet Plan</button>
<div id="result"></div>
<script>
async function submit() {
  const res = await fetch('/plan', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({
      weight: +document.getElementById('w').value,
      height: +document.getElementById('h').value,
      age: +document.getElementById('a').value,
      sugar: +document.getElementById('s').value,
      activity: document.getElementById('act').value,
      goal: document.getElementById('goal').value,
      condition: document.getElementById('cond').value
    })
  });
  const data = await res.json();
  document.getElementById('result').innerText = data.report;
}
</script>
</body></html>"""

@app.route('/')
def home():
    return render_template_string(HTML)

@app.route('/plan', methods=['POST'])
def plan():
    d = request.json
    bmi = calculate_bmi(d['weight'], d['height'])
    cal = calculate_calories(d['weight'], d['height'], d['age'], d['activity'], d['goal'])
    p, c, f = get_macros(cal, d['goal'])
    meals = get_meal_plan(d['goal'])
    avoid = get_avoid_list(d['condition'])
    report = f"""BMI: {bmi} ({interpret_bmi(bmi)})
Blood Sugar: {check_sugar(d['sugar'])}
Recommended Calories: {cal} kcal/day
Protein: {p}g | Carbs: {c}g | Fat: {f}g
Meal Plan:
  Breakfast : {meals['breakfast']}
  Lunch     : {meals['lunch']}
  Dinner    : {meals['dinner']}
  Snack     : {meals['snack']}
Avoid: {', '.join(avoid)}"""
    return jsonify({"report": report})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)