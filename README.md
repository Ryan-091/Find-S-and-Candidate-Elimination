# Concept Learning (Find-S & Candidate Elimination)

## Overview
This project implements two concept learning algorithms from scratch using Python:
- **Find-S Algorithm** – finds the most specific hypothesis consistent with all positive training examples
- **Candidate Elimination Algorithm** – maintains a version space (S and G boundaries) and narrows it with each example

The domain used is **University Admission Prediction** – predicting whether a student will be admitted based on 6 attributes.

---

## Files
| File | Description |
|------|-------------|
| `app.py` | Plain Python script – run directly from terminal |
| `demo.ipynb` | Jupyter Notebook version with markdown explanations |

---

## Dataset
**Domain:** University Admission Prediction

**Attributes:** GPA, Test Score, Experience, Letters of Recommendation, SOP, Interview

**Target:** Admit (Yes / No)

| Example | GPA | Test Score | Experience | Letters | SOP | Interview | Admit |
|---------|-----|------------|------------|---------|-----|-----------|-------|
| D1 | High | High | Yes | Strong | Strong | Good | Yes |
| D2 | High | High | No | Strong | Weak | Good | Yes |
| D3 | Medium | Low | No | Weak | Weak | Poor | No |
| D4 | High | Medium | Yes | Strong | Strong | Good | Yes |
| D5 | Low | Low | No | Weak | Weak | Poor | No |
| D6 | High | High | Yes | Weak | Strong | Good | Yes |

---

## Requirements
- Python 3.x
- NumPy
- Pandas

Install dependencies with:
```
pip install numpy pandas
```

---

## How to Run

**Python script:**
```
python assignment1.py
```

**Jupyter Notebook:**
```
jupyter notebook assignment1.ipynb
```
Or open `assignment1.ipynb` directly in VS Code or upload to Google Colab.

---

## Expected Output

**Find-S:**
```
Final Specific Hypothesis (S): ['High', '?', '?', '?', '?', 'Good']
```

**Candidate Elimination:**
```
Final S: ['High', '?', '?', '?', '?', 'Good']
Final G: ['High', '?', '?', '?', '?', '?']
         ['?', '?', '?', '?', '?', 'Good']
```

---

## Interpretation
A student is likely to be admitted if they have a **High GPA and a Good Interview**. At the general boundary, either condition alone may be a sufficient indicator.
