

import json
import math
import time

FOOD_DATA = [
    {"name": "Oatmeal with Banana",          "calories": 320, "protein": 10, "carbs": 60, "fat": 5,  "meal_time": ["breakfast"],         "tags": ["weight_loss", "diabetes", "vegetarian", "heart_health"]},
    {"name": "Grilled Chicken Salad",        "calories": 380, "protein": 40, "carbs": 15, "fat": 12, "meal_time": ["lunch", "dinner"],    "tags": ["weight_loss", "muscle_gain", "diabetes", "high_protein"]},
    {"name": "Brown Rice & Lentil Bowl",     "calories": 420, "protein": 18, "carbs": 70, "fat": 6,  "meal_time": ["lunch", "dinner"],    "tags": ["weight_loss", "vegetarian", "diabetes", "vegan"]},
    {"name": "Paneer Tikka & Roti",          "calories": 480, "protein": 22, "carbs": 45, "fat": 18, "meal_time": ["lunch", "dinner"],    "tags": ["muscle_gain", "vegetarian", "indian"]},
    {"name": "Egg White Omelette",           "calories": 200, "protein": 25, "carbs": 4,  "fat": 7,  "meal_time": ["breakfast"],         "tags": ["weight_loss", "muscle_gain", "diabetes", "high_protein"]},
    {"name": "Avocado Toast (Whole Grain)",  "calories": 350, "protein": 10, "carbs": 40, "fat": 16, "meal_time": ["breakfast"],         "tags": ["heart_health", "vegetarian", "weight_loss"]},
    {"name": "Dal Khichdi",                  "calories": 400, "protein": 15, "carbs": 68, "fat": 8,  "meal_time": ["lunch", "dinner"],    "tags": ["weight_loss", "vegetarian", "vegan", "indian", "diabetes"]},
    {"name": "Salmon with Quinoa",           "calories": 500, "protein": 42, "carbs": 35, "fat": 18, "meal_time": ["lunch", "dinner"],    "tags": ["muscle_gain", "heart_health", "high_protein"]},
    {"name": "Greek Yogurt Parfait",         "calories": 280, "protein": 18, "carbs": 38, "fat": 6,  "meal_time": ["breakfast", "snack"], "tags": ["weight_loss", "vegetarian", "heart_health"]},
    {"name": "Sprouts Salad",                "calories": 180, "protein": 12, "carbs": 28, "fat": 3,  "meal_time": ["snack", "lunch"],     "tags": ["weight_loss", "vegan", "vegetarian", "diabetes"]},
    {"name": "Chicken & Sweet Potato",       "calories": 450, "protein": 38, "carbs": 42, "fat": 10, "meal_time": ["lunch", "dinner"],    "tags": ["muscle_gain", "high_protein", "weight_loss"]},
    {"name": "Moong Dal Soup",               "calories": 220, "protein": 14, "carbs": 35, "fat": 4,  "meal_time": ["snack", "dinner"],    "tags": ["weight_loss", "vegan", "vegetarian", "indian", "diabetes"]},
    {"name": "Peanut Butter Banana Smoothie","calories": 420, "protein": 16, "carbs": 55, "fat": 14, "meal_time": ["breakfast", "snack"], "tags": ["muscle_gain", "vegetarian", "high_protein"]},
    {"name": "Mixed Vegetable Stir Fry",     "calories": 260, "protein": 8,  "carbs": 40, "fat": 7,  "meal_time": ["lunch", "dinner"],    "tags": ["weight_loss", "vegan", "vegetarian", "heart_health"]},
    {"name": "Tuna Salad Wrap",              "calories": 380, "protein": 32, "carbs": 35, "fat": 10, "meal_time": ["lunch"],              "tags": ["weight_loss", "muscle_gain", "high_protein"]},
    {"name": "Rajma Chawal",                 "calories": 480, "protein": 18, "carbs": 80, "fat": 8,  "meal_time": ["lunch", "dinner"],    "tags": ["vegetarian", "vegan", "indian", "muscle_gain"]},
    {"name": "Banana & Almond Butter",       "calories": 300, "protein": 8,  "carbs": 42, "fat": 12, "meal_time": ["snack", "breakfast"], "tags": ["muscle_gain", "vegetarian", "heart_health"]},
    {"name": "Vegetable Daliya",             "calories": 280, "protein": 9,  "carbs": 52, "fat": 5,  "meal_time": ["breakfast"],         "tags": ["weight_loss", "vegetarian", "diabetes", "indian"]},
    {"name": "Boiled Eggs & Toast",          "calories": 310, "protein": 20, "carbs": 28, "fat": 12, "meal_time": ["breakfast"],         "tags": ["weight_loss", "muscle_gain", "high_protein"]},
    {"name": "Fruit & Nut Bowl",             "calories": 340, "protein": 7,  "carbs": 58, "fat": 11, "meal_time": ["breakfast", "snack"], "tags": ["heart_health", "vegetarian", "vegan", "weight_loss"]},
]

def calculate_bmi(weight_kg, height_cm):
    height_m = height_cm / 100
    bmi = weight_kg / (height_m ** 2)
    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"
    return round(bmi, 1), category


def bmi_message(bmi, category, name):
    
    if category == "Underweight":
        return (f"  Hey {name}, your BMI is {bmi} which is a little on the lower side.\n"
                f"  No worries at all — we will make sure your meals are filling and nutritious!")
    elif category == "Normal":
        return (f"  Great news, {name}! Your BMI is {bmi} — that is right in the healthy range.\n"
                f"  Let us keep up the good work with a plan that supports your goal.")
    elif category == "Overweight":
        return (f"  Your BMI is {bmi}, {name}. That is okay — everyone starts somewhere.\n"
                f"  With the right meals and a little consistency, you will feel the difference soon!")
    else:
        return (f"  Your BMI is {bmi}, {name}. It is higher than ideal, but the fact that\n"
                f"  you are here trying to fix it is already a great step. Let us get you on track!")

def calculate_daily_calories(weight_kg, height_cm, age, gender, activity, goal):
    if gender.lower() == "male":
        bmr = 88.36 + (13.4 * weight_kg) + (4.8 * height_cm) - (5.7 * age)
    else:
        bmr = 447.6 + (9.25 * weight_kg) + (3.1 * height_cm) - (4.33 * age)

    activity_map = {
        "sedentary":   1.2,
        "light":       1.375,
        "moderate":    1.55,
        "active":      1.725,
        "very_active": 1.9,
    }
    tdee = bmr * activity_map.get(activity, 1.375)

    if goal == "weight_loss":
        return int(tdee - 500)
    elif goal == "muscle_gain":
        return int(tdee + 300)
    else:
        return int(tdee)

def cosine_similarity(vec_a, vec_b):
    dot   = sum(a * b for a, b in zip(vec_a, vec_b))
    mag_a = math.sqrt(sum(a ** 2 for a in vec_a))
    mag_b = math.sqrt(sum(b ** 2 for b in vec_b))
    if mag_a == 0 or mag_b == 0:
        return 0
    return dot / (mag_a * mag_b)

def food_to_vector(food):
    
    return [
        food["calories"] / 600,
        food["protein"]  / 50,
        food["carbs"]    / 100,
        food["fat"]      / 40,
    ]

def get_eligible_foods(user_profile):
    
    goal      = user_profile["goal"]
    diet_type = user_profile.get("diet_type", "any")
    target_calories_per_meal = user_profile["daily_calories"] // 3

    if goal == "weight_loss":
        ideal_vector = [target_calories_per_meal / 600, 0.6, 0.4, 0.2]
    elif goal == "muscle_gain":
        ideal_vector = [target_calories_per_meal / 600, 0.9, 0.5, 0.3]
    else:
        ideal_vector = [target_calories_per_meal / 600, 0.5, 0.5, 0.3]

    scored_foods = []

    for food in FOOD_DATA:
        tags = food["tags"]

        if goal not in tags and goal != "maintenance":
            continue

        if diet_type == "vegetarian" and "vegetarian" not in tags and "vegan" not in tags:
            continue
        if diet_type == "vegan" and "vegan" not in tags:
            continue

        allergies = user_profile.get("allergies", [])
        skip = False
        for allergy in allergies:
            if allergy.lower() in food["name"].lower():
                skip = True
                break
        if skip:
            continue

        food_vec = food_to_vector(food)
        score    = cosine_similarity(ideal_vector, food_vec)
        scored_foods.append((score, food))

    scored_foods.sort(key=lambda x: x[0], reverse=True)
    return scored_foods

def get_recommendations(user_profile):
    
    return [food for _, food in get_eligible_foods(user_profile)[:6]]

def generate_meal_plan(recommendations, daily_calories, user_profile=None):
    
    if user_profile:
        scored_foods = get_eligible_foods(user_profile)
    else:
        scored_foods = [(1.0, f) for f in recommendations]

    used = set()
    plan = {}

    for slot in ["breakfast", "lunch", "snack", "dinner"]:
        for score, food in scored_foods:
            if food["name"] in used:
                continue
            if slot in food.get("meal_time", [slot]):
                plan[slot] = food
                used.add(food["name"])
                break
       
        if slot not in plan:
            for score, food in scored_foods:
                if food["name"] not in used:
                    plan[slot] = food
                    used.add(food["name"])
                    break

    total = sum(plan[m]["calories"] for m in plan if plan.get(m))
    plan["total_calories"]  = total
    plan["target_calories"] = daily_calories
    return plan

def print_report(user_profile, bmi, bmi_category, meal_plan):
    name = user_profile["name"]
    goal = user_profile["goal"]
    cal  = user_profile["daily_calories"]

    print("\n" + "=" * 57)
    print("         YOUR PERSONAL DIET PLAN IS READY!")
    print("=" * 57)
    print()

    print(bmi_message(bmi, bmi_category, name))
    print()

    if goal == "weight_loss":
        print(f"  Based on your body stats, we recommend eating around")
        print(f"  {cal} calories a day to lose weight gradually and safely.")
    elif goal == "muscle_gain":
        print(f"  To help you build muscle, you will need roughly {cal} calories")
        print(f"  a day — enough fuel to train hard and recover well.")
    else:
        print(f"  To maintain your current weight, aim for about {cal} calories")
        print(f"  a day — enough to stay energised without overdoing it.")

    print()
    print("  Here is what we suggest you eat today:")
    print("-" * 57)

    meals  = ["breakfast", "lunch", "snack", "dinner"]
    labels = {
        "breakfast": " Morning Breakfast",
        "lunch":     "  Afternoon Lunch ",
        "snack":     "  Evening Snack    ",
        "dinner":    " Night Dinner     ",
    }

    for meal in meals:
        item = meal_plan.get(meal)
        if item:
            print(f"  {labels[meal]}: {item['name']}")
            print(f"                        {item['calories']} kcal  |  "
                  f"Protein: {item['protein']}g  |  Carbs: {item['carbs']}g  |  Fat: {item['fat']}g")
            print()

    print("-" * 57)

    total  = meal_plan["total_calories"]
    target = meal_plan["target_calories"]
    diff   = total - target

    print(f"  Total calories from these meals : {total} kcal")
    print(f"  Your daily calorie target       : {target} kcal")
    print()

    if diff > 50:
        print(f"  You are {diff} kcal over your target today.")
        print(f"  No big deal  maybe squeeze in a short walk after dinner! ")
    elif diff < -300:
        print(f"  You are {abs(diff)} kcal under your target  that is fine!")
        print(f"  Feel free to add a small snack like a banana or handful of nuts. ")
    else:
        print(f"  You are right on track perfectly within your daily target. ")

    print("=" * 57)

    print(f"\n  A few tips just for you, {name}:")
    print("-" * 57)

    tips = {
        "weight_loss": [
            "  Drink a glass of water before every meal. It helps",
            "  you feel full faster and eat a little less naturally.",
            "",
            "  Do not skip meals thinking it will speed things up ",
            "  skipping actually slows your metabolism down.",
            "",
            "  Try walking for at least 30 minutes a day. Even a",
            "  gentle evening walk makes a real difference over time.",
            "",
            "  Replace sugary drinks like cola or packaged juice with",
            "  plain water, nimbu paani, or green tea whenever you can.",
        ],
        "muscle_gain": [
            "  Eat something with protein within 30-40 minutes after",
            "  your workout  your muscles need it most right then.",
            "",
            "  Sleep 7-9 hours every night. Muscles actually grow",
            "  while you rest, not just while you lift!",
            "",
            "  Never skip meals  you need that calorie surplus to",
            "  have the energy to train and recover properly.",
            "",
            "  Stay consistent and be patient. Results take a few",
            "  weeks to show, but they will come if you stick to it.",
        ],
        "maintenance": [
            "  Keep your meals colourful different coloured veggies",
            "  mean different nutrients. Try to eat the rainbow!",
            "",
            "  Exercise at least 3-4 times a week. A mix of cardio",
            "  and strength training works best for maintenance.",
            "",
            "  Avoid eating out of boredom or stress try to eat",
            "  only when you are genuinely hungry.",
            "",
            "  Check in with yourself every few weeks and adjust",
            "  your diet if your goals or lifestyle change.",
        ],
    }
    for tip in tips.get(goal, []):
        print(f"  {tip}" if tip else "")

    print()
    print(f"  Remember  no diet is perfect on day one. Small,")
    print(f"  consistent steps are what get real results. You have")
    print(f"  got this, {name}! ")
    print("=" * 57 + "\n")

def main():
    print("\n" + "=" * 57)
    print("  HEALTH & DIET RECOMMENDATION SYSTEM  ")
    print("=" * 57)
    print()
    print("  Hi there! I am going to help you build a simple")
    print("  personalised diet plan based on your health profile.")
    print()
    print("  It will only take about a minute  just answer a")
    print("  few quick questions and I will do the rest. ")
    print()

    name = input("  First, what is your name? ").strip() or "Friend"
    print(f"\n  Nice to meet you, {name}! Let us get started.\n")

    age    = int(input("  How old are you? (in years): ").strip())
    gender = input("  What is your gender? (male / female): ").strip().lower()
    weight = float(input("  What is your current weight? (in kg): ").strip())
    height = float(input("  And your height? (in cm): ").strip())

    print()
    print("  How active are you on a typical day?")
    print("    1   Not very active  (mostly sitting, desk job)")
    print("    2   A little active  (light walks, 1-3 days/week)")
    print("    3   Moderately active (gym or sports 3-5 days/week)")
    print("    4    Very active      (hard training 6-7 days/week)")
    print("    5    Extremely active (athlete or physical job)")
    act_input = input("\n  Enter a number from 1 to 5: ").strip()
    act_map   = {
        "1": "sedentary", "2": "light",    "3": "moderate",
        "4": "active",    "5": "very_active",
        "sedentary": "sedentary", "light": "light",
        "moderate":  "moderate",  "active": "active",
        "very_active": "very_active",
    }
    activity = act_map.get(act_input.lower(), "moderate")

    print()
    print("  What is your main health goal right now?")
    print("    1   Lose some weight")
    print("    2    Build muscle and get stronger")
    print("    3   Just maintain my current weight")
    goal_input = input("\n  Enter 1, 2, or 3: ").strip()
    goal_map   = {
        "1": "weight_loss", "2": "muscle_gain",  "3": "maintenance",
        "weight_loss": "weight_loss", "muscle_gain": "muscle_gain",
        "maintenance": "maintenance", "weightloss":  "weight_loss",
        "musclegain":  "muscle_gain",
    }
    goal = goal_map.get(goal_input.lower().replace(" ", "_"), "maintenance")

    print()
    print("  Do you follow any particular diet?")
    print("    1   No preference (I eat everything)")
    print("    2    Vegetarian    (no meat or fish)")
    print("    3    Vegan         (no animal products at all)")
    diet_input = input("\n  Enter 1, 2, or 3: ").strip()
    diet_map   = {
        "1": "any", "2": "vegetarian", "3": "vegan",
        "any": "any", "vegetarian": "vegetarian", "vegan": "vegan",
    }
    diet_type = diet_map.get(diet_input.lower(), "any")

    print()
    allergies_input = input(
        "  Any food allergies I should know about?\n"
        "  (Type them separated by commas, or press Enter to skip): "
    ).strip()
    allergies = [a.strip() for a in allergies_input.split(",")] if allergies_input else []

    print()
    print(f"  Perfect, {name}! Give me just a moment...")
    time.sleep(1.0)
    print("  Calculating your BMI and daily calorie needs...")
    time.sleep(0.8)
    print("  Finding the best meals that match your profile...")
    time.sleep(1.0)
    print("  Almost ready...\n")
    time.sleep(0.5)

    bmi, bmi_category = calculate_bmi(weight, height)
    daily_calories    = calculate_daily_calories(weight, height, age, gender, activity, goal)

    user_profile = {
        "name":           name,
        "age":            age,
        "gender":         gender,
        "weight":         weight,
        "height":         height,
        "activity":       activity,
        "goal":           goal,
        "diet_type":      diet_type,
        "allergies":      allergies,
        "daily_calories": daily_calories,
    }

    recommendations = get_recommendations(user_profile)

    if not recommendations:
        print(f"\n  Hmm, {name}, I could not find meals matching all your filters.")
        print("  Try choosing 'No preference' for diet, or clear your allergy list.")
        return

    meal_plan = generate_meal_plan(recommendations, daily_calories, user_profile)
    print_report(user_profile, bmi, bmi_category, meal_plan)

    result = {
        "user":         user_profile,
        "bmi":          bmi,
        "bmi_category": bmi_category,
        "meal_plan":    meal_plan,
    }
    with open("last_recommendation.json", "w") as f:
        json.dump(result, f, indent=2)
    print("  Your results have been saved to 'last_recommendation.json'")
    print("  so you can refer back to them any time.\n")


if __name__ == "__main__":
    main()
