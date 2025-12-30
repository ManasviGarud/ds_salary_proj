# Data Scientist Salary Prediction 💼📊

This project predicts **Data Scientist salaries (USD)** using machine learning
based on job role, experience level, company size, location, and remote work ratio.

## Dataset
Source: DS Salaries Dataset  
Records: ~600  
Target variable: `salary_in_usd`

## Project Workflow
1. Data analysis and understanding
2. Data cleaning
3. Feature engineering (one-hot encoding)
4. Model training using Random Forest
5. Model evaluation

## Model Performance
- MAE: ~27,600 USD
- R² Score: ~0.55

## Tech Stack
- Python
- Pandas, NumPy
- Matplotlib, Seaborn
- Scikit-learn

## How to Run
```bash
pip install -r requirements.txt
python model.py
