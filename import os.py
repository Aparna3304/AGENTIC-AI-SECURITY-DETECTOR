import os
import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
from flask import Flask, jsonify, request

# ---------------------------
# Mock Data Loader
# ---------------------------
def load_logs():
    # Simulating system log entries
    np.random.seed(42)
    data = {
        'user_id': np.random.randint(1000, 1020, 200),
        'action': np.random.choice(['login', 'file_access', 'config_change', 'payment'], 200),
        'timestamp': pd.date_range(start='2025-08-01', periods=200, freq='H'),
        'bytes_transferred': np.random.randint(50, 5000, 200)
    }
    return pd.DataFrame(data)

# ---------------------------
# Anomaly Detector
# ---------------------------
def detect_anomalies(df):
    # Convert categorical action into dummy/indicator vars
    df_encoded = pd.get_dummies(df[['action']])
    df_features = pd.concat([df[['bytes_transferred']], df_encoded], axis=1)

    model = IsolationForest(contamination=0.05, random_state=42)
    df['anomaly'] = model.fit_predict(df_features)
    anomalies = df[df['anomaly'] == -1]
    return anomalies

# ---------------------------
# Patch Compliance Mock
# ---------------------------
def check_patch_compliance():
    # Simulated patch compliance scores
    modules = ['Finance', 'HR', 'Procurement', 'Logistics']
    compliance = {m: np.random.randint(60, 100) for m in modules}
    return compliance

# ---------------------------
# Flask App API
# ---------------------------
app = Flask(__name__)

@app.route('/anomalies', methods=['GET'])
def get_anomalies():
    logs = load_logs()
    anomalies = detect_anomalies(logs)
    return anomalies.to_json(orient='records')

@app.route('/compliance', methods=['GET'])
def get_compliance():
    compliance = check_patch_compliance()
    return jsonify(compliance)

@app.route('/')
def home():
    return "AI-Powered Security & Patch Compliance Tool is running."

if __name__ == '__main__':
    app.run(debug=True, port=5000)
