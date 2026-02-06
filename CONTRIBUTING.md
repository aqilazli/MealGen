# Contributing to Phi-3 Nutrition AI Coach

Thank you for your interest in contributing! This document provides guidelines for contributing to the project.

## How to Contribute

### Reporting Bugs

If you find a bug, please open an issue with:
- **Clear title** describing the problem
- **Steps to reproduce** the issue
- **Expected behavior** vs actual behavior
- **Environment details** (OS, Python version, GPU/CPU)
- **Error messages** or screenshots if applicable

### Suggesting Features

Feature suggestions are welcome! Please:
1. Check existing issues to avoid duplicates
2. Clearly describe the feature and its use case
3. Explain why it would be valuable
4. Provide examples or mockups if possible

### Submitting Pull Requests

1. **Fork the repository**
   ```bash
   git clone https://github.com/yourusername/phi3-nutrition-ai.git
   cd phi3-nutrition-ai
   ```

2. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make your changes**
   - Follow the code style (PEP 8 for Python)
   - Add comments for complex logic
   - Update documentation if needed

4. **Test your changes**
   - Ensure existing functionality still works
   - Add tests for new features
   - Test on different configurations if possible

5. **Commit with clear messages**
   ```bash
   git add .
   git commit -m "Add feature: brief description"
   ```

6. **Push and create PR**
   ```bash
   git push origin feature/your-feature-name
   ```
   Then open a Pull Request on GitHub

## Code Style Guidelines

### Python Code
- Follow **PEP 8** style guide
- Use meaningful variable names
- Add docstrings to functions and classes
- Keep functions focused and modular
- Maximum line length: 100 characters

**Example:**
```python
def calculate_bmi(weight_kg: float, height_cm: float) -> float:
    """
    Calculate Body Mass Index (BMI).

    Args:
        weight_kg: Weight in kilograms
        height_cm: Height in centimeters

    Returns:
        BMI value rounded to 1 decimal place
    """
    height_m = height_cm / 100
    bmi = weight_kg / (height_m ** 2)
    return round(bmi, 1)
```

### Documentation
- Update README.md for user-facing changes
- Update SETUP.md for installation changes
- Add inline comments for complex logic
- Use clear, concise language

### Commit Messages
- Use present tense ("Add feature" not "Added feature")
- Be specific and descriptive
- Reference issues when applicable

**Good examples:**
```
Add support for vegan meal plans
Fix calorie calculation bug in meal planner
Update requirements.txt for PyTorch 2.1
Refactor CatBoost model loading for performance
```

## Development Setup

1. **Install development dependencies**
   ```bash
   pip install -r requirements.txt
   pip install pytest black flake8  # Testing and linting
   ```

2. **Run tests**
   ```bash
   pytest tests/
   ```

3. **Format code**
   ```bash
   black .
   flake8 .
   ```

## Areas for Contribution

### High Priority
- [ ] Add unit tests for meal generation
- [ ] Implement dietary restriction filters (vegan, keto, etc.)
- [ ] Add API endpoint documentation
- [ ] Create web UI (Streamlit/Gradio)
- [ ] Add multi-language support

### Medium Priority
- [ ] Optimize model inference speed
- [ ] Add meal prep optimization
- [ ] Implement user feedback loop
- [ ] Add recipe recommendation system
- [ ] Create mobile app integration

### Documentation
- [ ] Add video tutorials
- [ ] Create API documentation
- [ ] Write blog posts about the project
- [ ] Translate documentation to other languages
- [ ] Add more usage examples

### Data & Models
- [ ] Expand recipe database
- [ ] Add more diverse training data
- [ ] Experiment with other LLMs (Llama, Gemma)
- [ ] Fine-tune for specific dietary needs
- [ ] Implement reinforcement learning from user feedback

## Project Structure

Understanding the codebase:

```
phi3-nutrition-ai/
├── Nutrition_phi3 model.ipynb  # Main training notebook
│   ├── Data loading
│   ├── CatBoost training
│   ├── Phi-3 fine-tuning
│   └── Evaluation
│
├── meal_generate.ipynb         # Meal generation
│   ├── NutritionAI class
│   ├── Model loading
│   ├── Meal planning logic
│   └── Example usage
│
├── dataset/                    # Data files
│   ├── recipes.csv
│   └── GYM.csv
│
├── user model/                 # Trained models
│   ├── CatBoost models (.cbm)
│   ├── preprocess.py
│   └── schema.json
│
└── evaluation/                 # Metrics and plots
```

## Testing Guidelines

### Unit Tests
```python
def test_bmi_calculation():
    """Test BMI calculation accuracy"""
    bmi = calculate_bmi(70, 170)
    assert abs(bmi - 24.2) < 0.1

def test_meal_plan_generation():
    """Test meal plan structure"""
    plan = generate_meal_plan(user_profile)
    assert len(plan) == 7  # 7 days
    assert all('Meals' in day for day in plan)
```

### Integration Tests
- Test full pipeline from user input to meal plan
- Test model loading and inference
- Test with various user profiles

### Performance Tests
- Measure inference time
- Check memory usage
- Test with large datasets

## Code Review Process

All PRs will be reviewed for:
1. **Functionality**: Does it work as intended?
2. **Code quality**: Is it clean and maintainable?
3. **Documentation**: Are changes documented?
4. **Tests**: Are there appropriate tests?
5. **Performance**: Does it impact speed or memory?

## Community Guidelines

- Be respectful and inclusive
- Provide constructive feedback
- Help newcomers get started
- Share knowledge and best practices
- Give credit where it's due

## Recognition

Contributors will be:
- Listed in the README.md contributors section
- Mentioned in release notes
- Credited in academic papers (if applicable)

## Questions?

- Open a **GitHub Discussion** for general questions
- Open an **Issue** for bug reports or feature requests
- Join our **Discord/Slack** (if available)

## License

By contributing, you agree that your contributions will be licensed under the same MIT License that covers the project.

---

**Thank you for contributing to Phi-3 Nutrition AI Coach! 🙏**
