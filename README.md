# ❤️ Heart Disease Prediction - End-to-End Machine Learning Project

## 📌 Project Overview
This project is an **End-to-End Machine Learning application** that predicts whether a person is likely to have **heart disease** based on medical and lifestyle-related health parameters.

The project covers the complete **Data Science pipeline**, starting from **problem understanding and exploratory data analysis (EDA)** to **model building, evaluation, and deployment using Streamlit**.

---

## 🎯 Problem Statement
The objective of this project is to build a machine learning model that can predict:

> **Whether a patient is at risk of heart disease or not**

This is a **binary classification problem** where the output is:

- **1 → High risk of heart disease**
- **0 → Low / no risk**

---

## 📂 Dataset Information
The dataset includes important health-related features such as:

- Age
- Resting Blood Pressure (RestingBP)
- Cholesterol
- Maximum Heart Rate (MaxHR)
- Fasting Blood Sugar
- Oldpeak
- Sex
- Chest Pain Type
- Resting ECG
- Exercise Angina
- ST Slope

**Target Variable:** `HeartDisease`

---

## 🔄 Project Workflow
The project follows the complete Machine Learning workflow:

1. **Problem Understanding**
2. **Data Collection & Loading**
3. **Data Cleaning**
   - Missing values check
   - Duplicate values check
   - Outlier detection
4. **Exploratory Data Analysis (EDA)**
   - Univariate analysis
   - Bivariate analysis
   - Correlation heatmap
5. **Feature Engineering**
   - Categorical encoding
   - Feature scaling
6. **Train-Test Split**
7. **Model Building**
   - Logistic Regression
   - Decision Tree
8. **Model Evaluation**
   - Accuracy Score
   - Confusion Matrix
   - Precision
   - Recall
   - F1 Score
9. **Model Deployment**
   - Streamlit application

---

## 🤖 Models Used
The following classification models were used:

- **Logistic Regression**
- **Decision Tree Classifier**

After comparing both models, **Decision Tree** was selected as the final model because it provided:

- Higher accuracy
- Better classification performance
- Lower false negatives

---

## 📊 Model Performance
**Final Model Selected:** `Decision Tree`

**Accuracy Achieved:** `85.86%`

Evaluation metrics used:

- Accuracy
- Confusion Matrix
- Precision
- Recall
- F1 Score

---

## 🚀 Deployment
The model is deployed using **Streamlit**.

The application takes user health inputs and predicts whether the person is likely to have heart disease.

### Run the app locally
```bash
python -m streamlit run app.py
