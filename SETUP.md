# Setup Guide

This guide will help you set up the Phi-3 Nutrition AI Coach on your local machine.

## Prerequisites

### System Requirements
- **OS**: Windows 10/11, Linux, or macOS
- **RAM**: 16GB minimum (8GB might work with 4-bit quantization)
- **GPU**: NVIDIA GPU with 6GB+ VRAM (recommended)
  - RTX 3060 or better recommended
  - CPU-only mode is possible but significantly slower
- **Storage**: 15GB free space
  - 4GB for Phi-3 base model
  - 2GB for fine-tuned adapters
  - 1GB for CatBoost models
  - 5GB for datasets and outputs
  - 3GB for Python environment

### Software Requirements
- Python 3.8 or higher (3.10+ recommended)
- CUDA 11.8+ (if using GPU)
- Git

## Step-by-Step Installation

### 1. Install Python

**Windows:**
```bash
# Download from python.org or use Microsoft Store
winget install Python.Python.3.11
```

**Linux/macOS:**
```bash
# Usually pre-installed, or use package manager
sudo apt install python3.11 python3-pip  # Ubuntu/Debian
brew install python@3.11                  # macOS
```

### 2. Install CUDA (For GPU Support)

**Windows/Linux:**
1. Download CUDA Toolkit 11.8 or 12.1 from [NVIDIA's website](https://developer.nvidia.com/cuda-downloads)
2. Install cuDNN
3. Verify installation:
```bash
nvidia-smi
nvcc --version
```

### 3. Clone the Repository

```bash
git clone https://github.com/yourusername/phi3-nutrition-ai.git
cd phi3-nutrition-ai
```

### 4. Create Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# Linux/macOS:
source venv/bin/activate
```

### 5. Install Dependencies

```bash
# Upgrade pip first
pip install --upgrade pip

# Install PyTorch with CUDA support (if you have GPU)
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

# Install other dependencies
pip install -r requirements.txt
```

**For CPU-only installation:**
```bash
pip install torch torchvision torchaudio
pip install -r requirements.txt
```

### 6. Download Base Model

The Phi-3 base model will be downloaded automatically on first run. Alternatively, download manually:

```python
from transformers import AutoModelForCausalLM, AutoTokenizer

model_name = "microsoft/Phi-3-mini-4k-instruct"
model = AutoModelForCausalLM.from_pretrained(model_name)
tokenizer = AutoTokenizer.from_pretrained(model_name)

model.save_pretrained("./phi3_base")
tokenizer.save_pretrained("./phi3_base")
```

### 7. Prepare Datasets

Create a `dataset/` folder and add your CSV files:

```
dataset/
├── recipes.csv       # Recipe database
└── GYM.csv          # User health data
```

**Required columns for `recipes.csv`:**
- `recipe_name`: Name of the recipe
- `calories_per_person`: Calories per serving
- `Protein_g`: Protein in grams
- `Carbs_g`: Carbohydrates in grams
- `Fats_g`: Fats in grams

**Required columns for `GYM.csv`:**
- User demographics (Age, Gender, Height, Weight)
- Health metrics (BMI, Blood Pressure, Cholesterol, etc.)
- Lifestyle factors (Activity Level, Sleep, Exercise Frequency)
- Nutritional targets (TARGET_CALORIES, TARGET_PROTEIN, etc.)

### 8. Prepare Models

#### CatBoost Models
Place your trained CatBoost models in the `user model/` folder:
```
user model/
├── catboost_reco_calories.cbm
├── catboost_reco_protein.cbm
├── catboost_reco_carbs.cbm
├── catboost_reco_fats.cbm
├── preprocess.py
└── schema.json
```

#### Fine-tuned Phi-3 Checkpoint
Place your fine-tuned checkpoint in `phi3_finetuned/` folder:
```
phi3_finetuned/
├── adapter_config.json
├── adapter_model.safetensors
└── tokenizer files
```

**Note**: On first run, the system will merge the adapter with the base model and save it to `phi3_merged_standard/` for faster subsequent loads.

### 9. Verify Installation

Run a quick test:

```python
python -c "import torch; import transformers; import catboost; print('✓ All imports successful')"
```

Check GPU availability:
```python
python -c "import torch; print(f'CUDA available: {torch.cuda.is_available()}')"
```

### 10. Run the Application

**Jupyter Notebook:**
```bash
jupyter notebook meal_generate.ipynb
```

**Python Script:**
```bash
python meal_generate.py  # (if you extract the notebook to a .py file)
```

## Troubleshooting

### Issue: CUDA Out of Memory

**Solution:**
- Use 4-bit quantization (already enabled in the code)
- Reduce batch size
- Close other GPU-intensive applications
- Use CPU mode if GPU memory is insufficient

### Issue: Model Download Fails

**Solution:**
```bash
# Use Hugging Face CLI
pip install huggingface_hub
huggingface-cli login
huggingface-cli download microsoft/Phi-3-mini-4k-instruct
```

### Issue: CatBoost Import Error

**Solution:**
```bash
pip install --upgrade catboost
# On some systems:
pip install catboost --no-binary catboost
```

### Issue: Slow Inference

**Solutions:**
- Ensure GPU is being used (check with `nvidia-smi`)
- Use merged model instead of loading adapter each time
- Enable Flash Attention if supported
- Consider using smaller model variants

### Issue: Module Not Found (preprocess.py)

**Solution:**
Ensure `user model/preprocess.py` exists with these functions:
- `load_schema(path)`
- `transform_with_schema(df, mode, schema)`

## Model Training (Optional)

If you want to train your own models from scratch:

### Train CatBoost Models
1. Prepare your training data in `dataset/GYM.csv`
2. Open `Nutrition_phi3 model.ipynb`
3. Run the CatBoost training cells
4. Models will be saved to `user model/`

### Fine-tune Phi-3
1. Prepare Q&A dataset for nutrition advice
2. Open `Nutrition_phi3 model.ipynb`
3. Follow the fine-tuning process
4. Checkpoint saved to `phi3_finetuned/`

## Performance Optimization

### For Faster Inference:
1. **Use the merged model** (automatically created on first run)
2. **Enable Flash Attention**:
   ```bash
   pip install flash-attn
   ```
3. **Use BetterTransformer**:
   ```python
   model = model.to_bettertransformer()
   ```
4. **Compile the model** (PyTorch 2.0+):
   ```python
   model = torch.compile(model)
   ```

### For Lower Memory Usage:
1. **8-bit quantization**:
   ```python
   BitsAndBytesConfig(load_in_8bit=True)
   ```
2. **Gradient checkpointing** (training only)
3. **Offload to CPU** when not in use

## Next Steps

Once setup is complete:
1. Review the [README.md](README.md) for usage examples
2. Try the example user profile in `meal_generate.ipynb`
3. Customize the recipe database for your needs
4. Train with your own data
5. Deploy as an API (see README.md for FastAPI example)

## Support

- **Issues**: Open a GitHub issue
- **Discussions**: Use GitHub Discussions for questions
- **Documentation**: Check the README.md and code comments

## Updates

Keep your installation up to date:
```bash
git pull origin main
pip install -r requirements.txt --upgrade
```

---

**Happy Meal Planning! 🥗**
