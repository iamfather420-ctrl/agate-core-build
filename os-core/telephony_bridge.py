#!/usr/bin/env python3
import os
import json
import time
import subprocess
import shutil

class AgateTelephonyBridge:
    def __init__(self):
        self.node_path = os.path.expanduser("~/.agate_node/")
        self.vault_path = os.path.join(self.node_path, "vault")
        self.ledger_file = os.path.join(self.vault_path, "consensus_memory.json")
        self.interfaces_file = os.path.join(self.vault_path, "api_interfaces.json")

    def capture_live_hardware_states(self):
        print("--- Querying Live Device Hardware Subsystems ---")
        telemetry_data = {
            "network_operator": "OFFLINE_FALLBACK",
            "data_state": "DISCONNECTED",
            "signal_strength": "UNKNOWN",
            "timestamp": int(time.time())
        }

        # Check for Termux:API binary with a strict 3-second timeout protection
        api_binary = shutil.which("termux-telephony-deviceinfo")
        if api_binary:
            try:
                raw_output = subprocess.check_output(
                    [api_binary], 
                    stderr=subprocess.DEVNULL, 
                    timeout=3.0
                )
                parsed = json.loads(raw_output.decode('utf-8'))
                telemetry_data["network_operator"] = parsed.get("network_operator_name", "UNKNOWN")
                telemetry_data["data_state"] = parsed.get("data_state", "UNKNOWN")
                telemetry_data["signal_strength"] = parsed.get("data_activity", "UNKNOWN")
                print("[SUCCESS] Live hardware telemetry extracted via Termux:API.")
                return telemetry_data
            except subprocess.TimeoutExpired:
                print("[WARNING] Termux:API hardware hook hung up. Enforcing non-blocking fallback routing.")
            except Exception as e:
                print(f"[INFO] Hardware read bypassed: {str(e)}")
        else:
            print("[INFO] Termux:API package binaries absent. Emulating localized loopback layer.")

        return telemetry_data

    def commit_bridge_telemetry(self):
        if not os.path.exists(self.interfaces_file):
            print("[ERROR] api_interfaces.json configuration missing from vault.")
            return

        telemetry = self.capture_live_hardware_states()
        
        log_payload = {
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
            "status": "SECURE_EXECUTION",
            "payload": {
                "node_routing": "LOCAL_PRODUCTION_NODE_LOOPBACK",
                "action": "BRIDGE_TELEMETRY_SYNC",
                "telemetry_matrix": telemetry
            }
        }

        ledger_data = []
        if os.path.exists(self.ledger_file) and os.path.getsize(self.ledger_file) > 0:
            with open(self.ledger_file, "r") as f:
                try:
                    loaded = json.load(f)
                    if isinstance(loaded, list):
                        ledger_data = loaded
                    elif isinstance(loaded, dict):
                        ledger_data = [loaded]
                except Exception:
                    ledger_data = []

        ledger_data.append(log_payload)

        try:
            tmp_file = f"{self.ledger_file}.tmp"
            with open(tmp_file, "w") as f:
                json.dump(ledger_data, f, indent=4)
            os.replace(tmp_file, self.ledger_file)
            print("[SUCCESS] Telephony metrics safely committed to consensus ledger.")
        except Exception as e:
            print(f"[ERROR] Telephony ledger write failure: {str(e)}")

if __name__ == "__main__":
    bridge = AgateTelephonyBridge()
    bridge.commit_bridge_telemetry()
