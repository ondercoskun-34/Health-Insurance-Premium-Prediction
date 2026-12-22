# Health Insurance Premium Prediction

A machine learning project that estimates health insurance costs based on demographic and personal health-related features.

## Project Overview

- Exploratory Data Analysis (EDA)
- Data Cleaning and Preprocessing
- One-Hot Encoding
- Regression Model Comparison
- Model Deployment with Streamlit

## Dataset

- 1,337 records after data cleaning
- 8 input features after encoding
- Target variable: Insurance Charges

## Best Model Performance

**Gradient Boosting Regressor**

| Metric | Score |
|---|---:|
| R² | 0.9009 |
| RMSE | 4268.28 |
| MAE | 2517.47 |

## Technologies

Python, Pandas, NumPy, Scikit-learn, XGBoost, Matplotlib, Seaborn, Streamlit

## Application

![Health Insurance Premium Prediction](prediction_v2.png) 

The interactive Streamlit application estimates insurance costs based on age, BMI, gender, smoking status, number of children, and region.

## Installation

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Dataset Source

[Medical Insurance Dataset](https://github.com/stedy/Machine-Learning-with-R-datasets/blob/master/insurance.csv)

## Author

**Önder Coşkun | Data Scientist**
