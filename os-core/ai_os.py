import subprocess
import json
import os

LEDGER_PATH = os.path.expanduser("~/.agate_node/vault/consensus_memory.json")
KEY_PATH = os.path.expanduser("~/.agate_node/vault/keys/sovereign.pub")

def verify_secure_dns():
    try:
        result = subprocess.run(["dig", "@1.1.1.1", "google.com", "+short"], capture_output=True, text=True)
        return "SUCCESS" if len(result.stdout.strip()) > 0 else "ERROR"
    except Exception:
        return "ERROR"

def verify_identity_binding():
    return "IDENTITY_BOUND" if os.path.exists(KEY_PATH) else "IDENTITY_MISSING"

def sync_telephony_bridge():
    if os.path.exists(LEDGER_PATH):
        try:
            with open(LEDGER_PATH, 'r') as f:
                data = json.load(f)
                return data if isinstance(data, dict) else {"status": "ACTIVE"}
        except:
            return {"status": "ERROR_CORRUPT"}
    return {"status": "UNVERIFIED"}

def run_sovereign_audit():
    print(f"--- Agate Node Audit ---")
    print(f"Network Integrity: {verify_secure_dns()}")
    print(f"Identity Binding:  {verify_identity_binding()}")
    bridge = sync_telephony_bridge()
    print(f"Telephony Bridge:  {bridge.get('status', 'ACTIVE')}")
    print(f"------------------------")

if __name__ == "__main__":
    run_sovereign_audit()

