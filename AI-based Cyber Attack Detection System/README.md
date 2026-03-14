# AI-based Cyber Attack Detection System

## Overview
This Python-based system monitors network traffic in real-time, uses machine learning to detect cyber attacks (port scanning, DDoS, abnormal behavior), and generates alerts/logs.

## Setup
1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
2. Run the system:
   ```
   python main.py
   ```

## Features
- Packet capture using Scapy.
- ML classification for threats.
- Real-time alerts and logging.

## Usage
Requires admin privileges for packet capture. Monitors default interface.

## Models & Demo
Uses RandomForestClassifier trained on features: src_port, dst_port, size, proto, rate.

**Sample Output:**
```
Packet #2: Port Scan (0.92) - ALERT!
Packet #4: DDoS (0.88) - ALERT!
```

Run `python sim_demo.py` for full demo.
`python main.py <interface>` (admin) for live.

**Files:**
- detector.py: ML logic
- main.py: Sniffer
- train_model.py: Training


