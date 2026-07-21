from flask import Flask, render_template

app = Flask(__name__)

menu = {
    "Monday": {
        "Breakfast": {"Food": "Poha + Tea", "Calories": "350 kcal", "Protein": "8 g", "Carbs": "62 g", "Fat": "7 g"},
        "Lunch": {"Food": "Dal, Rice, Roti", "Calories": "700 kcal", "Protein": "22 g", "Carbs": "95 g", "Fat": "15 g"},
        "Dinner": {"Food": "Paneer Curry, Roti", "Calories": "650 kcal", "Protein": "28 g", "Carbs": "55 g", "Fat": "22 g"}
    },

    "Tuesday": {
        "Breakfast": {"Food": "Upma + Tea", "Calories": "320 kcal", "Protein": "7 g", "Carbs": "58 g", "Fat": "6 g"},
        "Lunch": {"Food": "Rajma Rice", "Calories": "720 kcal", "Protein": "20 g", "Carbs": "98 g", "Fat": "14 g"},
        "Dinner": {"Food": "Veg Biryani", "Calories": "680 kcal", "Protein": "15 g", "Carbs": "90 g", "Fat": "18 g"}
    },

    "Wednesday": {
        "Breakfast": {"Food": "Idli + Sambar", "Calories": "340 kcal", "Protein": "10 g", "Carbs": "60 g", "Fat": "5 g"},
        "Lunch": {"Food": "Chole, Rice, Roti", "Calories": "730 kcal", "Protein": "24 g", "Carbs": "92 g", "Fat": "16 g"},
        "Dinner": {"Food": "Mix Veg + Roti", "Calories": "610 kcal", "Protein": "18 g", "Carbs": "65 g", "Fat": "14 g"}
    },

    "Thursday": {
        "Breakfast": {"Food": "Paratha + Curd", "Calories": "420 kcal", "Protein": "12 g", "Carbs": "48 g", "Fat": "18 g"},
        "Lunch": {"Food": "Dal Fry + Rice", "Calories": "690 kcal", "Protein": "21 g", "Carbs": "90 g", "Fat": "15 g"},
        "Dinner": {"Food": "Kadhi + Rice", "Calories": "620 kcal", "Protein": "16 g", "Carbs": "82 g", "Fat": "12 g"}
    },

    "Friday": {
        "Breakfast": {"Food": "Bread Butter + Tea", "Calories": "310 kcal", "Protein": "8 g", "Carbs": "45 g", "Fat": "10 g"},
        "Lunch": {"Food": "Aloo Gobi + Roti", "Calories": "670 kcal", "Protein": "15 g", "Carbs": "88 g", "Fat": "18 g"},
        "Dinner": {"Food": "Pav Bhaji", "Calories": "640 kcal", "Protein": "14 g", "Carbs": "86 g", "Fat": "20 g"}
    },

    "Saturday": {
        "Breakfast": {"Food": "Dosa + Chutney", "Calories": "360 kcal", "Protein": "9 g", "Carbs": "64 g", "Fat": "8 g"},
        "Lunch": {"Food": "Veg Pulao + Raita", "Calories": "710 kcal", "Protein": "18 g", "Carbs": "96 g", "Fat": "16 g"},
        "Dinner": {"Food": "Manchurian + Fried Rice", "Calories": "760 kcal", "Protein": "17 g", "Carbs": "102 g", "Fat": "24 g"}
    },

    "Sunday": {
        "Breakfast": {"Food": "Poori Bhaji", "Calories": "480 kcal", "Protein": "10 g", "Carbs": "60 g", "Fat": "20 g"},
        "Lunch": {"Food": "Special Veg Thali", "Calories": "850 kcal", "Protein": "26 g", "Carbs": "110 g", "Fat": "24 g"},
        "Dinner": {"Food": "Noodles + Spring Roll", "Calories": "720 kcal", "Protein": "15 g", "Carbs": "98 g", "Fat": "22 g"}
    }
}

@app.route("/")
def home():
    return render_template("index.html", menu=menu)

if __name__ == "__main__":
    app.run(debug=True)