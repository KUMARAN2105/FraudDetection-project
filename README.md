# Fraud Detection Project

This project is a fraud detection system that uses machine learning to identify suspicious transactions. It trains a CatBoost classifier on transaction features such as amount, tap duration, retry count, tokenization status, and transaction hour.

## Features
- Trains a fraud detection model using CatBoost
- Handles imbalanced data with SMOTE
- Saves the trained model as a `.cbm` file
- Includes a simple web interface for transaction risk analysis

## Project Files
- `train_model.py` - trains the fraud detection model
- `app.py` - runs the web application
- `templates/index.html` - frontend page for the app
- `fraud_dataset_inr_replaced-2.csv` - dataset used for training
- `fraud_model.cbm` - trained machine learning model

## How to Run
1. Install the required Python packages:
   ```bash
   pip install pandas catboost imbalanced-learn streamlit plotly
   ```
2. Train the model:
   ```bash
   python train_model.py
   ```
3. Run the app:
   ```bash
   streamlit run app.py
   ```

## Purpose
The goal of this project is to improve financial transaction security by detecting potentially fraudulent activity in real time.
