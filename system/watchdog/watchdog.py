import time
import subprocess
import sys
import os

# adaugă rădăcina proiectului în sys.path
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.append(ROOT)

from system.health.health import health_check

def watchdog():
    while True:
        status = health_check()
        if not all(status.values()):
            subprocess.call(["python3", "system/recovery/recovery.py"])
        time.sleep(10)

if __name__ == "__main__":
    watchdog()
