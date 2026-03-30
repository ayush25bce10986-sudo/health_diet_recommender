#  Health & Diet Recommendation System

A beginner-friendly AI/ML project that recommends personalized meal plans based on your health profile. Built using Python — no external libraries required.

---

##  Problem Statement

Many people struggle to find meals that match their health goals (weight loss, muscle gain, or maintenance), dietary preferences (vegetarian, vegan, etc.), and calorie needs. Generic diet charts don't account for individual differences.

This system solves that by asking the user a few simple questions and generating a **personalized daily meal plan** using a combination of rule-based filtering and a machine learning technique called **Cosine Similarity**.

---

##  How It Works

The system uses two complementary techniques:

### 1. Rule-Based Filtering
Filters meals based on:
- Health **goal** (weight loss / muscle gain / maintenance)
- **Dietary preference** (any / vegetarian / vegan)
- **Food allergies** (excluded from recommendations)

### 2. Cosine Similarity (ML Technique)
Each meal is represented as a **numeric vector** of its nutritional values (calories, protein, carbs, fat). The system builds an **ideal vector** based on your goal and daily calorie target, then ranks all eligible meals by how closely they match — using cosine similarity.

### 3. BMI & Calorie Calculator
- **BMI** is calculated using weight and height
- **Daily calorie target** is calculated using the **Harris-Benedict formula**, factoring in age, gender, and activity level
- The calorie target adjusts based on goal (−500 kcal for weight loss, +300 for muscle gain)

---

##  Project Structure

```
health_diet_recommender/
│
├── recommender.py          
├── test_recommender.py      
├── last_recommendation.json 
└── README.md                
```

---

##  How to Run

### Requirements
- Python 3.7 or higher
- No external packages needed (uses only built-in `math` and `json`)

### Step 1: Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/health-diet-recommender.git
cd health-diet-recommender
```

### Step 2: Run the Interactive Program
```bash
python recommender.py
```

You will be asked to enter:
| Input | Example |
|-------|---------|
| Name | tanuj|
| Age | 22 |
| Gender | male |
| Weight (kg) | 58 |
| Height (cm) | 160 |
| Activity level | moderate |
| Goal | weight_loss |
| Diet preference | vegetarian |
| Allergies | peanut (or press Enter to skip) |

### Step 3: View Your Meal Plan
The system will print a full report and save it to `last_recommendation.json`.

---

##  Run Automated Tests

To verify the system works correctly with multiple profiles:
```bash
python test_recommender.py
```

Expected output: 4 test cases, all passing 

---

##  Sample Output

```
=======================================================
         HEALTH & DIET RECOMMENDATION REPORT
=======================================================
  Name        : tanuj
  BMI         : 22.7 (Normal)
  Goal        : Weight Loss
  Diet Type   : Vegetarian
  Daily Target: 1620 kcal
-------------------------------------------------------
    RECOMMENDED MEAL PLAN
-------------------------------------------------------
    Breakfast   : Oatmeal with Banana
                     320 kcal | P:10g C:60g F:5g
    Lunch       : Dal Khichdi
                     400 kcal | P:15g C:68g F:8g
    Snack       : Sprouts Salad
                     180 kcal | P:12g C:28g F:3g
    Dinner      : Mixed Vegetable Stir Fry
                     260 kcal | P:8g C:40g F:7g
-------------------------------------------------------
   Total Calories     : 1160 kcal
   Your Daily Target  : 1620 kcal
   Difference         : -460 (under budget ✓)
=======================================================
```

---

##  Food Dataset

The system includes **20 meals** tagged with health attributes:

| Tag | Meaning |
|-----|---------|
| `weight_loss` | Low-calorie, high-satiety meals |
| `muscle_gain` | High-protein, calorie-dense meals |
| `maintenance` | Balanced macro meals |
| `vegetarian` | No meat or fish |
| `vegan` | No animal products |
| `diabetes` | Low glycemic index options |
| `heart_health` | Low saturated fat, high fiber |
| `indian` | Indian cuisine options |

---

##  ML Concepts Used

| Concept | How It's Applied |
|---------|-----------------|
| Feature Vectors | Each food → [calories, protein, carbs, fat] as a vector |
| Cosine Similarity | Measures angle between user's ideal vector and food vector |
| Rule-Based AI | Filters meals by goal, diet type, and allergies |
| Harris-Benedict Formula | Estimates daily calorie needs |
| BMI Formula | Classifies user health status |

---

##  Possible Future Improvements

- Add a web interface using Flask or Streamlit
- Expand food dataset with 100+ items from a CSV file
- Use k-Nearest Neighbors (kNN) for more advanced recommendations
- Add weekly meal planning across 7 days
- Include micronutrients (iron, calcium, vitamin C)

---

##  Author

Built as a BYOP (Bring Your Own Project) submission for the **Fundamentals of AI and ML** course.

---

##  License

This project is open-source and free to use for educational purposes.
