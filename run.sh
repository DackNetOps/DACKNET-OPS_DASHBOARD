#!/bin/bash
echo "Installing requirements..."
pip install PyQt5 psutil requests --break-system-packages 2>/dev/null || pip install PyQt5 psutil requests
echo "Launching DackNet-Ops..."
python3 dacknet_gui.py
