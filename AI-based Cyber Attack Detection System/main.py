#!/usr/bin/env python3
"""
AI-based Cyber Attack Detection System - Main Application
Captures network packets, detects attacks using ML.
Requires admin privileges.
"""

import sys
import time
import logging
from scapy.all import sniff, IP, TCP, UDP
from detector import AttackDetector

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s', 
                    handlers=[logging.FileHandler('detection.log'), logging.StreamHandler()])
logger = logging.getLogger(__name__)

def analyze_packet(packet):
    if IP not in packet:
        return
    detector = AttackDetector()
    attack_type, prob = detector.predict(packet)
    if prob > 0.7:  # Threshold
        alert = f"ALERT: {attack_type} detected! Probability: {prob:.2f} | Packet: {packet.summary()}"
        logger.warning(alert)
        print(alert)
    else:
        logger.debug(f"Normal traffic: {packet.summary()}")

def main(interface='eth0', count=0):
    logger.info(f"Starting packet capture on {interface}...")
    logger.info("Press Ctrl+C to stop.")
    
    try:
        sniff(iface=interface, prn=analyze_packet, count=count, store=0)
    except KeyboardInterrupt:
        logger.info("Capture stopped.")
    except Exception as e:
        logger.error(f"Error: {e}")
        logger.info("Try running as administrator and check interface name with 'scapy.interfaces()'")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        interface = sys.argv[1]
    else:
        interface = 'eth0'  # Windows may use 'Ethernet'
    main(interface)

