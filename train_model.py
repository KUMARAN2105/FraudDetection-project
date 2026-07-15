import pandas as pd
from catboost import CatBoostClassifier
from imblearn.over_sampling import SMOTE
import pickle

# 1. Load Data
df = pd.read_csv('fraud_dataset_inr_replaced-2.csv')

# 2. Preprocessing
df['timestamp'] = pd.to_datetime(df['timestamp'])
df['hour'] = df['timestamp'].dt.hour
features = ['transaction_amount', 'tap_duration_ms', 'retry_count', 'is_tokenized', 'hour']
X = df[features]
y = df['fraud_label']

# 3. Handling Imbalance (For High Accuracy)
sm = SMOTE(random_state=42)
X_res, y_res = sm.fit_resample(X, y)

# 4. Model Training
model = CatBoostClassifier(iterations=1000, learning_rate=0.05, depth=8, verbose=0)
model.fit(X_res, y_res)

# 5. Save the model
model.save_model('fraud_model.cbm')
print("Model trained and saved as fraud_model.cbm!")