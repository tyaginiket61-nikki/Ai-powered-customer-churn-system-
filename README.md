# AI-Powered Customer Churn Prediction System

## Overview

The AI-Powered Customer Churn Prediction System is a Machine Learning project designed to predict whether a customer is likely to leave a company based on their historical behavior and account information.

The project leverages the **XGBoost Classifier**, a powerful gradient boosting algorithm, to identify customers at risk of churn and help businesses take proactive retention measures.

---

## Project Highlights

- Built an end-to-end customer churn prediction pipeline
- Performed data cleaning and preprocessing
- Conducted Exploratory Data Analysis (EDA)
- Applied feature engineering and encoding techniques
- Trained and optimized an XGBoost model
- Evaluated model performance using classification metrics
- Generated actionable business insights for customer retention

---

## Problem Statement

Customer churn is one of the biggest challenges for subscription-based and service-oriented businesses. Acquiring new customers is often more expensive than retaining existing ones.

This project aims to predict customer churn using Machine Learning, enabling businesses to identify high-risk customers and implement targeted retention strategies.

---

## Dataset

The dataset contains customer-related information such as:

- Customer Demographics
- Tenure
- Contract Type
- Monthly Charges
- Total Charges
- Internet Service
- Payment Method
- Customer Support Usage
- Subscription Details
- Churn Status (Target Variable)

---

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-Learn
- XGBoost
- Jupyter Notebook

---

## Project Workflow

### 1. Data Collection
- Loaded customer churn dataset.
- Explored dataset structure and feature distribution.

### 2. Data Preprocessing
- Handled missing values.
- Removed inconsistencies and duplicates.
- Encoded categorical features.
- Prepared data for model training.

### 3. Exploratory Data Analysis (EDA)
- Analyzed churn distribution.
- Identified important customer behavior patterns.
- Visualized key business insights.

### 4. Feature Engineering
- Selected relevant features.
- Transformed categorical variables.
- Prepared features for machine learning models.

### 5. Model Training
- Split dataset into training and testing sets.
- Trained an XGBoost Classifier.
- Tuned model parameters for improved performance.

### 6. Model Evaluation
Evaluated performance using:

- Accuracy Score
- Precision
- Recall
- F1 Score
- ROC-AUC Score
- Confusion Matrix

### 7. Prediction
Generated churn predictions for new customer records.

---

## Results

The XGBoost model successfully identified customers likely to churn by learning patterns from historical customer data.

Business benefits include:

- Early identification of at-risk customers
- Improved customer retention strategies
- Reduced revenue loss
- Data-driven decision-making

---

## Project Structure

```text
AI-Customer-Churn-Prediction/
│
├── data/
│   └── customer_churn.csv
│
├── notebooks/
│   └── churn_prediction.ipynb
│
├── models/
│   └── xgboost_model.pkl
│
├── images/
│   ├── churn_distribution.png
│   ├── feature_importance.png
│   └── confusion_matrix.png
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Installation

### Clone the Repository

```bash
git clone https://github.com/your-username/ai-customer-churn-prediction.git
```

### Navigate to the Project Directory

```bash
cd ai-customer-churn-prediction
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Notebook

```bash
jupyter notebook
```

Open the notebook and run all cells.

---

## Sample Visualizations

### Customer Churn Distribution

```markdown
![Churn Distribution](images/churn_distribution.png)
```

### Feature Importance

```markdown
![Feature Importance](images/feature_importance.png)
```

### Confusion Matrix

```markdown
![Confusion Matrix](images/confusion_matrix.png)
```

---

## Business Impact

- Predicts customer churn before it occurs
- Helps businesses retain valuable customers
- Supports targeted marketing campaigns
- Improves customer lifetime value (CLV)
- Enables proactive decision-making

---

## Future Improvements

- Deploy using FastAPI and Streamlit
- Real-time churn prediction API
- Hyperparameter optimization using Optuna
- Model monitoring and retraining pipeline
- Integration with customer relationship management (CRM) systems

---

## Key Skills Demonstrated

- Machine Learning
- XGBoost
- Classification Modeling
- Data Preprocessing
- Feature Engineering
- Exploratory Data Analysis (EDA)
- Model Evaluation
- Business Analytics

---

## Author

**Niket Tyagi**

Aspiring Machine Learning Engineer with expertise in Machine Learning, NLP, Data Science, and Generative AI.

---

⭐ If you found this project useful, consider giving it a star.
