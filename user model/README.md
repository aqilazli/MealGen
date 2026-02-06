# User Model Folder

This folder contains the trained CatBoost models and preprocessing utilities for nutritional target prediction.

## Required Files

### CatBoost Models (4 files)

1. **`catboost_reco_calories.cbm`**
   - Predicts optimal daily calorie intake
   - Input: User profile features
   - Output: Daily calories (e.g., 2000-3000)

2. **`catboost_reco_protein.cbm`**
   - Predicts optimal daily protein intake
   - Input: User profile features
   - Output: Daily protein in grams (e.g., 80-150g)

3. **`catboost_reco_carbs.cbm`**
   - Predicts optimal daily carbohydrate intake
   - Input: User profile features
   - Output: Daily carbs in grams (e.g., 150-300g)

4. **`catboost_reco_fats.cbm`**
   - Predicts optimal daily fat intake
   - Input: User profile features
   - Output: Daily fats in grams (e.g., 40-80g)

### Preprocessing Files (2 files)

5. **`preprocess.py`**
   - Contains feature transformation logic
   - Required functions:
     - `load_schema(path)`: Loads feature schema from JSON
     - `transform_with_schema(df, mode, schema)`: Transforms user data

6. **`schema.json`**
   - Defines feature columns and categorical variables
   - Specifies feature engineering rules
   - Example structure:
   ```json
   {
     "feature_cols": ["Age", "Weight_kg", "Height_cm", "BMI", ...],
     "categorical_cols": ["Gender", "Goal", "Activity_Level", ...],
     "numeric_cols": ["Age", "Weight_kg", "Height_cm", ...],
     "target_cols": ["TARGET_CALORIES", "TARGET_PROTEIN", ...]
   }
   ```

## Training Your Own Models

If you want to train your own CatBoost models:

### 1. Prepare Training Data
- Use the `dataset/GYM.csv` file with user profiles
- Ensure all required columns are present
- Include target values (TARGET_CALORIES, etc.)

### 2. Train Models

```python
from catboost import CatBoostRegressor, Pool
import pandas as pd

# Load data
df = pd.read_csv('../dataset/GYM.csv')

# Prepare features
X = df[feature_cols]
y_calories = df['TARGET_CALORIES']

# Define categorical features
cat_features = ['Gender', 'Goal', 'Activity_Level', ...]

# Train model
model = CatBoostRegressor(
    iterations=1000,
    learning_rate=0.05,
    depth=6,
    loss_function='RMSE',
    verbose=100
)

model.fit(X, y_calories, cat_features=cat_features)

# Save model
model.save_model('catboost_reco_calories.cbm')
```

### 3. Repeat for All Targets
Train separate models for:
- Calories
- Protein
- Carbohydrates
- Fats

## Model Performance

Expected performance metrics:
- **RMSE**: < 150 for calories, < 15 for macros
- **R² Score**: > 0.85
- **MAE**: < 100 for calories, < 10 for macros

## preprocess.py Template

```python
import json
import pandas as pd
from typing import Tuple

class Schema:
    def __init__(self, data):
        self.feature_cols = data.get('feature_cols', [])
        self.categorical_cols = data.get('categorical_cols', [])
        self.numeric_cols = data.get('numeric_cols', [])
        self.target_cols = data.get('target_cols', [])

def load_schema(path: str) -> Schema:
    """Load schema from JSON file"""
    with open(path, 'r') as f:
        data = json.load(f)
    return Schema(data)

def transform_with_schema(df: pd.DataFrame, mode: str, schema: Schema) -> Tuple[pd.DataFrame, pd.DataFrame]:
    """
    Transform dataframe according to schema

    Args:
        df: Input dataframe
        mode: 'profile_only' or 'full' (with targets)
        schema: Schema object

    Returns:
        X: Feature dataframe
        y: Target dataframe (empty if mode='profile_only')
    """
    # Select features
    X = df[schema.feature_cols].copy()

    # Handle missing values
    for col in schema.numeric_cols:
        if col in X.columns:
            X[col] = X[col].fillna(X[col].median())

    for col in schema.categorical_cols:
        if col in X.columns:
            X[col] = X[col].fillna('Unknown')

    # Return targets if available
    if mode == 'full' and all(col in df.columns for col in schema.target_cols):
        y = df[schema.target_cols].copy()
    else:
        y = pd.DataFrame()

    return X, y
```

## schema.json Template

```json
{
  "feature_cols": [
    "Age", "Weight_kg", "Height_cm", "BMI",
    "Blood_Pressure_Systolic", "Blood_Pressure_Diastolic",
    "Cholesterol_Level", "Blood_Sugar_Level",
    "Daily_Steps", "Sleep_Hours",
    "Gender", "Goal", "Activity_Level", "BMI_Category",
    "Chronic_Disease", "Allergies", "Dietary_Habits",
    "Exercise_Frequency", "Alcohol_Consumption", "Smoking_Habit"
  ],
  "categorical_cols": [
    "Gender", "Goal", "Activity_Level", "BMI_Category",
    "Chronic_Disease", "Allergies", "Dietary_Habits",
    "Exercise_Frequency", "Alcohol_Consumption", "Smoking_Habit"
  ],
  "numeric_cols": [
    "Age", "Weight_kg", "Height_cm", "BMI",
    "Blood_Pressure_Systolic", "Blood_Pressure_Diastolic",
    "Cholesterol_Level", "Blood_Sugar_Level",
    "Daily_Steps", "Sleep_Hours"
  ],
  "target_cols": [
    "TARGET_CALORIES", "TARGET_PROTEIN", "TARGET_CARBS", "TARGET_FATS"
  ]
}
```

## Notes

- CatBoost models are binary files (`.cbm`) and can be loaded directly
- Models are typically 1-5 MB each
- Training requires `dataset/GYM.csv` with target values
- For production, regularly retrain with new user data
- Consider A/B testing model versions before deployment

## Troubleshooting

**Issue**: Model fails to load
- Ensure CatBoost version matches (see `requirements.txt`)
- Check file permissions
- Verify file is not corrupted

**Issue**: Feature mismatch
- Check that `schema.json` matches your data
- Ensure all categorical features are properly encoded
- Verify feature order is consistent

**Issue**: Poor predictions
- Retrain with more diverse data
- Tune hyperparameters (depth, learning_rate, iterations)
- Add feature engineering (e.g., BMI categories, age groups)
- Check for data quality issues
