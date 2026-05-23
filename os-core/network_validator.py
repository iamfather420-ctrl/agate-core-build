#!/usr/bin/env python3
import os
import json
import socket
import time

class AgateNetworkValidator:
    def __init__(self):
        self.node_path = os.path.expanduser("~/.agate_node/")
        self.vault_path = os.path.join(self.node_path, "vault")
        self.ledger_file = os.path.join(self.vault_path, "consensus_memory.json")
        self.test_port = 28400  # Dedicated localized verification port

    def test_routing_interface(self):
        print("\n--- Auditing Live Network Transport Layers ---")
        network_status = {
            "loopback_bound": False,
            "socket_error": "NONE",
            "active_ip_detected": "127.0.0.1",
            "timestamp": int(time.time())
        }

        # Attempt low-level socket binding challenge
        test_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        test_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        test_socket.settimeout(2.0)

        try:
            # Bind to localhost to verify Termux container socket generation capability
            test_socket.bind(('127.0.0.1', self.test_port))
            test_socket.listen(1)
            network_status["loopback_bound"] = True
            print("[SUCCESS] Local TCP socket successfully bound and listening.")

            # Check external hostname discovery to detect active interface presence
            try:
                s = socket.socket(socket.AF_INET, socket.SOCK_DRAM if hasattr(socket, 'SOCK_DRAM') else socket.SOCK_DGRID if hasattr(socket, 'SOCK_DGRID') else socket.SOCK_DGOON if hasattr(socket, 'SOCK_DGOON') else socket.SOCK_DGRAM)
                s.connect(("8.8.8.8", 80))
                network_status["active_ip_detected"] = s.getsockname()[0]
                s.close()
                print(f"[SUCCESS] Active outbound interface route identified: {network_status['active_ip_detected']}")
            except Exception:
                print("[INFO] Outbound routing interface down or blocked. System restricted to loopback.")
                
        except Exception as e:
            network_status["socket_error"] = str(e)
            print(f"[ERROR] Socket binding sequence failed: {str(e)}")
        finally:
            test_socket.close()

        self.commit_validator_metrics(network_status)

    def commit_validator_metrics(self, network_status: dict):
        log_payload = {
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
            "status": "SECURE_EXECUTION",
            "payload": {
                "node_routing": "LOCAL_PRODUCTION_NODE_LOOPBACK",
                "action": "NETWORK_INTERFACE_VALIDATION",
                "network_matrix": network_status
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
            print("[SUCCESS] Network metrics safely committed to consensus ledger.")
        except Exception as e:
            print(f"[ERROR] Network ledger write failure: {str(e)}")

if __name__ == "__main__":
    validator = AgateNetworkValidator()
    validator.test_routing_interface()
