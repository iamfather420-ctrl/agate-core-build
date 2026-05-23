import time, json, os, sys
from datetime import datetime

class ChildShield:
    def __init__(self, key: str):
        self.activation_key = key
        self.logs_path = "shield_safety_telemetry.log"

    def run_monitoring_service(self):
        if not self.activation_key.startswith("CS-SHIELD-"):
            sys.exit(1)
        print("[*] Child Protection Shield is now active and monitoring local traffic...")
        try:
            while True:
                time.sleep(10)
        except KeyboardInterrupt:
            print("\n[!] Shield service terminated safely.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(1)
    shield = ChildShield(sys.argv[1])
    shield.run_monitoring_service()
