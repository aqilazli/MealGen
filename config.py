"""
Configuration file for Phi-3 Nutrition AI Coach

Modify these settings to match your local setup.
"""

import os

# ==============================================================================
# PATH CONFIGURATION
# ==============================================================================

# Base path - automatically set to the directory containing this file
BASE_PATH = os.path.dirname(os.path.abspath(__file__))

# Model paths
USER_MODEL_DIR = os.path.join(BASE_PATH, "user model")
PHI3_ADAPTER_PATH = os.path.join(BASE_PATH, "phi3_finetuned")
MERGED_MODEL_PATH = os.path.join(BASE_PATH, "phi3_merged_standard")

# Dataset paths
DATASET_DIR = os.path.join(BASE_PATH, "dataset")
RECIPE_PATH = os.path.join(DATASET_DIR, "recipes.csv")
GYM_PATH = os.path.join(DATASET_DIR, "GYM.csv")

# Output paths
OUTPUT_DIR = os.path.join(BASE_PATH, "output")
EVALUATION_DIR = os.path.join(BASE_PATH, "evaluation")

# ==============================================================================
# MODEL CONFIGURATION
# ==============================================================================

# Phi-3 Base Model
PHI3_BASE_MODEL = "microsoft/Phi-3-mini-4k-instruct"

# Quantization Settings
# Options: "4bit", "8bit", "16bit", None
QUANTIZATION_MODE = "4bit"

# Device
# Options: "auto", "cuda", "cpu"
DEVICE = "auto"

# ==============================================================================
# GENERATION SETTINGS
# ==============================================================================

# Text generation parameters
MAX_NEW_TOKENS = 200
TEMPERATURE = 0.7
DO_SAMPLE = True
TOP_P = 0.9
TOP_K = 50

# ==============================================================================
# CATBOOST MODEL FILES
# ==============================================================================

CATBOOST_MODELS = {
    "TARGET_CALORIES": "catboost_reco_calories.cbm",
    "TARGET_PROTEIN": "catboost_reco_protein.cbm",
    "TARGET_CARBS": "catboost_reco_carbs.cbm",
    "TARGET_FATS": "catboost_reco_fats.cbm",
}

# ==============================================================================
# MEAL PLANNING SETTINGS
# ==============================================================================

# Number of meals per day
MEALS_PER_DAY = 4  # Breakfast, Lunch, Dinner, Snack

# Meal types
MEAL_TYPES = ["Breakfast", "Lunch", "Dinner", "Snack"]

# Calorie thresholds for recipe filtering
CALORIE_THRESHOLDS = {
    "fat_burn": 500,      # Max calories per recipe for fat burn goal
    "muscle_gain": 300,   # Min protein per recipe for muscle gain goal
    "maintenance": None   # No filtering for maintenance
}

# ==============================================================================
# DEFAULT VALUES
# ==============================================================================

# Default nutritional targets (used if CatBoost models fail)
DEFAULT_TARGETS = {
    "Calories": 2000,
    "Protein": 120,
    "Carbs": 200,
    "Fats": 60
}

# ==============================================================================
# ADVANCED SETTINGS
# ==============================================================================

# Memory optimization
USE_GRADIENT_CHECKPOINTING = False  # Set True to save memory during training
USE_FLASH_ATTENTION = False  # Set True if flash-attn is installed

# Logging
VERBOSE = True  # Set False to reduce console output
LOG_FILE = os.path.join(BASE_PATH, "nutrition_ai.log")

# Caching
USE_MODEL_CACHE = True  # Cache merged model to avoid re-merging
CACHE_DIR = os.path.join(BASE_PATH, ".cache")

# ==============================================================================
# VALIDATION
# ==============================================================================

def validate_config():
    """Validate configuration and create necessary directories"""

    # Create directories if they don't exist
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    os.makedirs(EVALUATION_DIR, exist_ok=True)
    os.makedirs(DATASET_DIR, exist_ok=True)
    os.makedirs(USER_MODEL_DIR, exist_ok=True)

    if USE_MODEL_CACHE:
        os.makedirs(CACHE_DIR, exist_ok=True)

    # Validate required files
    required_files = {
        "Recipe Database": RECIPE_PATH,
        "Gym Dataset": GYM_PATH,
    }

    missing_files = []
    for name, path in required_files.items():
        if not os.path.exists(path):
            missing_files.append(f"  - {name}: {path}")

    if missing_files:
        print("⚠️  Warning: Required files not found:")
        for file in missing_files:
            print(file)
        print("\nSee dataset/README.md for data file requirements.")

    # Validate CatBoost models
    missing_models = []
    for target, filename in CATBOOST_MODELS.items():
        path = os.path.join(USER_MODEL_DIR, filename)
        if not os.path.exists(path):
            missing_models.append(f"  - {target}: {filename}")

    if missing_models:
        print("\n⚠️  Warning: CatBoost models not found:")
        for model in missing_models:
            print(model)
        print("\nSee 'user model/README.md' for training instructions.")
        print("The system will use default target values.\n")

    return len(missing_files) == 0 and len(missing_models) == 0

# ==============================================================================
# ENVIRONMENT VARIABLES (Optional)
# ==============================================================================

# You can override settings using environment variables
# Example: export PHI3_DEVICE="cuda:0"

DEVICE = os.getenv("PHI3_DEVICE", DEVICE)
QUANTIZATION_MODE = os.getenv("PHI3_QUANTIZATION", QUANTIZATION_MODE)
BASE_PATH = os.getenv("PHI3_BASE_PATH", BASE_PATH)

if __name__ == "__main__":
    print("🔧 Phi-3 Nutrition AI Coach - Configuration")
    print("=" * 60)
    print(f"Base Path: {BASE_PATH}")
    print(f"Device: {DEVICE}")
    print(f"Quantization: {QUANTIZATION_MODE}")
    print(f"Recipe Database: {RECIPE_PATH}")
    print("=" * 60)

    is_valid = validate_config()

    if is_valid:
        print("\n✅ Configuration validated successfully!")
    else:
        print("\n⚠️  Configuration has warnings. See above for details.")
