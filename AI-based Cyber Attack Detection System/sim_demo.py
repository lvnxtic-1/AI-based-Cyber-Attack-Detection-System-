#!/usr/bin/env python3
"""
Simulation demo for AI Cyber Attack Detection System.
Generates fake packets and shows detection output.
"""

import random
import time
from scapy.packet import Raw
from scapy.layers.inet import IP, TCP
from detector import AttackDetector

detector = AttackDetector()

print("=== AI Cyber Attack Detection System - Simulation Demo ===")
print("Analyzing simulated network traffic...\n")

packets = []
attack_types = ['Normal', 'Port Scan', 'DDoS', 'Abnormal']

for i in range(20):
    # Simulate packet
    src_port = random.randint(1, 65535)
    dst_port = random.choice([80, 443, random.randint(1000, 5000)])
    pkt = IP()/TCP(sport=src_port, dport=dst_port)/Raw(load=b"A"*random.randint(50, 200))
    
    attack, prob = detector.predict(pkt)
    
    summary = f"IP {pkt.src}:{pkt.sport} > {pkt.dst}:{pkt.dport} | Size: {len(pkt)}"
    status = f"{attack} (Prob: {prob:.2f})"
    
    print(f"Packet #{i+1}: {summary} | {status}")
    
    if prob > 0.7:
        print(f"  !!! ALERT: {attack} detected !!!\\n")
    else:
        print()
    
    time.sleep(0.5)

print("Demo complete. Check detection.log for logs.")
print("For real detection, run 'python main.py' as admin.")
