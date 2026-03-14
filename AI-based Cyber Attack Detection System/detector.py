import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from joblib import dump, load
import os
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class AttackDetector:
    def __init__(self, model_path='model.joblib'):
        self.model_path = model_path
        self.scaler = StandardScaler()
        self.model = RandomForestClassifier(n_estimators=100, random_state=42)
        self.trained = False
        self.load_model()

    def load_model(self):
        if os.path.exists(self.model_path):
            self.model = load(self.model_path)
            self.trained = True
            logger.info("Model loaded successfully.")
        else:
            logger.warning("No pre-trained model found. Will train on first use.")

    def extract_features(self, packet):
        # Simulate feature extraction: src_port, dst_port, size, protocol, packet_rate
        features = [
            packet.get('sport', 0),
            packet.get('dport', 0),
            len(packet),
            packet.proto if hasattr(packet, 'proto') else 0,
            1.0  # Placeholder for rate
        ]
        return np.array(features).reshape(1, -1)

    def preprocess(self, features):
        if not self.trained:
            return features
        return self.scaler.transform(features)

    def predict(self, packet):
        features = self.extract_features(packet)
        features = self.preprocess(features)
        prediction = self.model.predict(features)[0]
        probability = self.model.predict_proba(features)[0].max()
        attack_types = {0: 'Normal', 1: 'Port Scan', 2: 'DDoS', 3: 'Abnormal'}
        return attack_types.get(prediction, 'Unknown'), probability

    def train(self, training_data):
        # Placeholder training data format: list of (features, label)
        if len(training_data) < 10:
            logger.warning("Insufficient training data.")
            return
        X = np.array([feat for feat, _ in training_data])
        y = np.array([label for _, label in training_data])
        X_scaled = self.scaler.fit_transform(X)
        self.model.fit(X_scaled, y)
        dump(self.model, self.model_path)
        dump(self.scaler, 'scaler.joblib')
        self.trained = True
        logger.info("Model trained and saved.")

