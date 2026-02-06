# 📂 Project Structure

Complete overview of the Phi-3 Nutrition AI Coach project organization.

## Directory Tree

```
phi3-nutrition-ai/
│
├── 📄 README.md                      # Main project documentation
├── 📄 QUICKSTART.md                  # Quick start guide (5 min setup)
├── 📄 SETUP.md                       # Detailed setup instructions
├── 📄 CONTRIBUTING.md                # Contribution guidelines
├── 📄 LICENSE                        # MIT License
├── 📄 PROJECT_STRUCTURE.md           # This file
│
├── 📄 requirements.txt               # Python dependencies
├── 📄 .gitignore                     # Git ignore rules
├── 📄 config.py                      # Configuration settings
│
├── 📓 Nutrition_phi3 model.ipynb     # Main training notebook
├── 📓 meal_generate.ipynb            # Meal generation notebook
├── 🐍 example_usage.py               # Example Python script
│
├── 📁 dataset/                       # Data files
│   ├── 📄 README.md                  # Dataset documentation
│   ├── 📊 recipes.csv                # Recipe database (user-provided)
│   └── 📊 GYM.csv                    # User health data (user-provided)
│
├── 📁 user model/                    # CatBoost models & preprocessing
│   ├── 📄 README.md                  # Model documentation
│   ├── 🤖 catboost_reco_calories.cbm # Calorie prediction model
│   ├── 🤖 catboost_reco_protein.cbm  # Protein prediction model
│   ├── 🤖 catboost_reco_carbs.cbm    # Carbs prediction model
│   ├── 🤖 catboost_reco_fats.cbm     # Fats prediction model
│   ├── 🐍 preprocess.py              # Data preprocessing utilities
│   └── 📄 schema.json                # Feature schema definition
│
├── 📁 phi3_finetuned/                # Fine-tuned Phi-3 checkpoint
│   ├── 📄 adapter_config.json        # LoRA adapter configuration
│   ├── 🤖 adapter_model.safetensors  # Adapter weights
│   └── 📄 [tokenizer files]          # Tokenizer configuration
│
├── 📁 phi3_merged_standard/          # Merged model (auto-generated)
│   ├── 📄 config.json                # Model configuration
│   ├── 🤖 model.safetensors          # Merged model weights
│   └── 📄 [tokenizer files]          # Tokenizer files
│
└── 📁 evaluation/                    # Evaluation metrics & visualizations
    ├── 📊 phi3_confusion_matrix.png  # Classification metrics
    ├── 📊 phi3_text_evaluation.png   # Text generation quality
    ├── 📊 meal_plan_evaluation.png   # Meal plan accuracy
    ├── 📊 rouge_bert_evaluation.png  # ROUGE & BERT scores
    └── 📄 evaluation_report.json     # Detailed metrics
```

## File Descriptions

### 📄 Documentation Files

| File | Purpose | When to Read |
|------|---------|--------------|
| `README.md` | Complete project overview, features, usage | First thing to read |
| `QUICKSTART.md` | Get started in 5 minutes | When you want to try it quickly |
| `SETUP.md` | Detailed installation & troubleshooting | When installing or having issues |
| `CONTRIBUTING.md` | How to contribute to the project | When you want to contribute |
| `PROJECT_STRUCTURE.md` | This file - project organization | To understand the codebase |

### 🐍 Python Files

| File | Purpose | Type |
|------|---------|------|
| `config.py` | Configuration settings & paths | Config |
| `example_usage.py` | Runnable example script | Example |
| `preprocess.py` (in user model/) | Data transformation utilities | Utility |

### 📓 Jupyter Notebooks

| Notebook | Purpose | Use Case |
|----------|---------|----------|
| `Nutrition_phi3 model.ipynb` | Train CatBoost & fine-tune Phi-3 | Model training |
| `meal_generate.ipynb` | Generate meal plans interactively | Meal generation |

### 📁 Data Folders

#### `dataset/`
Contains training data and recipe database.

**Contents:**
- `recipes.csv` - Recipe database with nutritional info
- `GYM.csv` - User profiles for CatBoost training
- `README.md` - Data format documentation

**Size:** Variable (typically 10-100 MB)

#### `user model/`
Contains trained CatBoost models and preprocessing utilities.

**Contents:**
- 4 CatBoost models (.cbm files) - ~1-5 MB each
- `preprocess.py` - Feature transformation code
- `schema.json` - Feature definitions

**Purpose:** Predict nutritional targets from user profiles

#### `phi3_finetuned/`
Fine-tuned Phi-3 checkpoint using LoRA adapters.

**Contents:**
- `adapter_config.json` - LoRA configuration
- `adapter_model.safetensors` - Adapter weights (~100-500 MB)
- Tokenizer files

**Note:** This is the output from training in `Nutrition_phi3 model.ipynb`

#### `phi3_merged_standard/`
**Auto-generated** on first run. Contains the merged base model + adapters.

**Contents:**
- Full model weights (~4 GB)
- Configuration and tokenizer

**Purpose:** Faster loading for subsequent runs (avoids re-merging)

**Note:** Can be deleted to force re-merge from checkpoint

#### `evaluation/`
Evaluation metrics and visualizations.

**Contents:**
- PNG images - Confusion matrices, metric plots
- JSON report - Detailed evaluation results

**Purpose:** Track model performance and quality

## Workflow

### 1️⃣ First Time Setup
```
User
  ↓
Install dependencies (requirements.txt)
  ↓
Prepare datasets (dataset/)
  ↓
Add CatBoost models (user model/)
  ↓
Add fine-tuned checkpoint (phi3_finetuned/)
```

### 2️⃣ First Run
```
Run meal_generate.ipynb or example_usage.py
  ↓
System checks for phi3_merged_standard/
  ↓
Not found → Merge adapter into base model
  ↓
Save to phi3_merged_standard/
  ↓
Generate meal plan
```

### 3️⃣ Subsequent Runs
```
Run meal_generate.ipynb
  ↓
Load merged model from phi3_merged_standard/
  ↓
(Much faster - no merge needed!)
  ↓
Generate meal plan
```

### 4️⃣ Training New Models
```
Open Nutrition_phi3 model.ipynb
  ↓
Train CatBoost models → Save to user model/
  ↓
Fine-tune Phi-3 → Save to phi3_finetuned/
  ↓
Evaluate → Save plots to evaluation/
  ↓
Delete phi3_merged_standard/ to force re-merge
```

## File Sizes (Approximate)

| Component | Size | Storage Type |
|-----------|------|--------------|
| Base Phi-3 model (download) | ~4 GB | Cached by transformers |
| Fine-tuned adapter | ~300 MB | phi3_finetuned/ |
| Merged model | ~4 GB | phi3_merged_standard/ |
| CatBoost models | ~10 MB | user model/ |
| Datasets | ~50 MB | dataset/ |
| **Total** | ~8-9 GB | - |

## Git Tracked vs Ignored

### ✅ Tracked by Git
- Documentation (README.md, SETUP.md, etc.)
- Code files (.py, .ipynb)
- Configuration templates
- Small metadata files

### ❌ Ignored by Git (see .gitignore)
- Large model files (*.cbm, *.safetensors, *.bin)
- Generated models (phi3_merged_standard/)
- Cache files
- Virtual environments
- IDE settings

**Reason:** Model files are too large for GitHub. Use Git LFS or external hosting.

## How to Navigate

### I want to...

**...understand the project**
→ Read `README.md`

**...get started quickly**
→ Follow `QUICKSTART.md`

**...install properly**
→ Follow `SETUP.md`

**...generate a meal plan**
→ Run `meal_generate.ipynb` or `example_usage.py`

**...train my own models**
→ Open `Nutrition_phi3 model.ipynb`

**...understand the data format**
→ Read `dataset/README.md`

**...understand the models**
→ Read `user model/README.md`

**...contribute code**
→ Read `CONTRIBUTING.md`

**...customize settings**
→ Edit `config.py`

**...see model performance**
→ Check `evaluation/` folder

## Dependencies Between Files

```
example_usage.py
    ↓ imports
meal_generate.ipynb (NutritionAI class)
    ↓ uses
config.py (paths & settings)
    ↓ references
user model/preprocess.py
    ↓ loads
user model/schema.json

AND

NutritionAI class
    ↓ loads
user model/*.cbm (CatBoost models)
    ↓ loads
phi3_merged_standard/ (or creates from phi3_finetuned/)
    ↓ loads
dataset/recipes.csv
```

## Best Practices

### For Users
1. ✅ Start with `QUICKSTART.md`
2. ✅ Keep `dataset/` and `user model/` updated
3. ✅ Delete `phi3_merged_standard/` if you update `phi3_finetuned/`
4. ✅ Use `config.py` instead of hardcoding paths

### For Developers
1. ✅ Update documentation when changing structure
2. ✅ Keep notebooks clean and well-commented
3. ✅ Use relative paths (via `config.py`)
4. ✅ Add new models to `.gitignore` if large

### For Contributors
1. ✅ Read `CONTRIBUTING.md` first
2. ✅ Test changes with both notebooks and scripts
3. ✅ Update `README.md` for user-facing changes
4. ✅ Run validation before committing

---

**Questions about project structure?** Open a GitHub issue or discussion!
