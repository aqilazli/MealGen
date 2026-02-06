# Dataset Folder

This folder should contain the CSV files required for the Phi-3 Nutrition AI Coach.

## Required Files

### 1. `recipes.csv`
Recipe database with nutritional information.

**Required Columns:**
- `recipe_name` (string): Name of the recipe
- `calories_per_person` (float): Calories per serving
- `Protein_g` (float): Protein in grams
- `Carbs_g` (float): Carbohydrates in grams
- `Fats_g` (float): Fats in grams
- `cooking_time` (optional): Preparation time
- `difficulty` (optional): Recipe difficulty level
- `cuisine` (optional): Cuisine type

**Example:**
```csv
recipe_name,calories_per_person,Protein_g,Carbs_g,Fats_g
Grilled Chicken Salad,350,45,15,12
Salmon with Quinoa,480,38,42,18
Vegetable Stir Fry,280,12,35,8
```

### 2. `GYM.csv`
User health and fitness data for training CatBoost models.

**Required Columns:**
- `Gender` (string): Male/Female
- `Age` (int): User age in years
- `Weight_kg` (float): Weight in kilograms
- `Height_cm` (float): Height in centimeters
- `BMI` (float): Body Mass Index
- `Goal` (string): fat_burn/muscle_gain/maintenance
- `Activity_Level` (string): Sedentary/Light/Moderate/Very Active
- `BMI_Category` (string): Underweight/Normal weight/Overweight/Obese
- `Blood_Pressure_Systolic` (int): Systolic BP
- `Blood_Pressure_Diastolic` (int): Diastolic BP
- `Cholesterol_Level` (int): Total cholesterol mg/dL
- `Blood_Sugar_Level` (int): Fasting blood sugar mg/dL
- `Daily_Steps` (int): Average daily steps
- `Sleep_Hours` (float): Average sleep per night
- `Chronic_Disease` (string): Disease name or "None"
- `Allergies` (string): Allergies or "None"
- `Dietary_Habits` (string): Vegetarian/Non-Vegetarian/Vegan
- `Exercise_Frequency` (string): Daily/3-4 times a week/etc.
- `Alcohol_Consumption` (string): None/Occasional/Moderate/Heavy
- `Smoking_Habit` (string): Non-smoker/Former/Current

**Target Columns (for training):**
- `TARGET_CALORIES` (int): Optimal daily calories
- `TARGET_PROTEIN` (float): Optimal daily protein in grams
- `TARGET_CARBS` (float): Optimal daily carbs in grams
- `TARGET_FATS` (float): Optimal daily fats in grams

**Example:**
```csv
Gender,Age,Weight_kg,Height_cm,BMI,Goal,Activity_Level,TARGET_CALORIES,TARGET_PROTEIN
Female,30,65,165,23.9,muscle_gain,Moderate,2200,120
Male,25,80,180,24.7,fat_burn,Very Active,2500,150
```

## Data Sources

You can compile these datasets from:
1. **Recipe Databases**:
   - USDA FoodData Central
   - Recipe websites with nutritional info (AllRecipes, MyFitnessPal)
   - Custom recipes with calculated macros

2. **User Health Data**:
   - Anonymized gym member data (with consent)
   - Health survey responses
   - Fitness app data exports
   - Synthetic data generation (for testing)

## Privacy Notice

⚠️ **Important**: Ensure all user health data is:
- Anonymized (remove personally identifiable information)
- Collected with proper consent
- Compliant with HIPAA/GDPR regulations
- Secured and not committed to public repositories

## Sample Data

For testing purposes, you can generate synthetic data using:

```python
import pandas as pd
import numpy as np

# Generate sample recipe data
recipes = pd.DataFrame({
    'recipe_name': ['Recipe ' + str(i) for i in range(100)],
    'calories_per_person': np.random.randint(200, 800, 100),
    'Protein_g': np.random.randint(10, 60, 100),
    'Carbs_g': np.random.randint(20, 80, 100),
    'Fats_g': np.random.randint(5, 40, 100)
})
recipes.to_csv('recipes.csv', index=False)

# Generate sample user data
users = pd.DataFrame({
    'Gender': np.random.choice(['Male', 'Female'], 200),
    'Age': np.random.randint(18, 65, 200),
    'Weight_kg': np.random.uniform(50, 120, 200),
    'Height_cm': np.random.uniform(150, 200, 200),
    # ... add other columns
})
users.to_csv('GYM.csv', index=False)
```

## Notes

- The `.gitignore` file is configured to NOT exclude these CSVs by default
- If your datasets are very large (>100MB), consider using Git LFS
- For production, store datasets in secure cloud storage (AWS S3, Azure Blob)
- Regularly update recipes with seasonal/trending meals
