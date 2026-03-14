#!/usr/bin/env python3
"""
Script to train the ML model with sample data.
"""

import numpy as np
from detector import AttackDetector

# Sample training data: (features, label) 0:Normal, 1:PortScan, 2:DDoS, 3:Abnormal
training_data = [
    # Normal
    ([80, 443, 100, 6, 1.0], 0),
    ([443, 80, 150, 6, 0.5], 0),
    # Port Scan (high dst port variance, low size)
    ([1024, 1025, 40, 6, 10.0], 1),
    ([5000, 5001, 50, 17, 20.0], 1),
    # DDoS (high rate, small packets to same dst)
    ([80, 80, 60, 17, 100.0], 2),
    ([53, 53, 50, 17, 200.0], 2),
    # Abnormal
    ([9999, 9999, 1000, 255, 5.0], 3),
]

detector = AttackDetector()
detector.train(training_data)
print("Training complete. Model saved.")

