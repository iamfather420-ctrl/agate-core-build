#!/usr/bin/env python3
"""AGATE-gated local routing entry point.

The identity header is verified using a per-node HMAC key supplied through
runtime secret configuration. No development key or synthetic success path
is included.
"""
import hashlib
import json
import os
import sys
import time
from pathlib import Path

# The repository uses a hyphenated directory name, so add it explicitly.
_SECURITY_DIR = Path(__file__).resolve().parents[1] / "security-pipeline"
sys.path.insert(0, str(_SECURITY_DIR))
from agate_identity_header import HeaderError, verify_header  # noqa: E402


class FreedomSimAIOS:
    def __init__(self):
        self.node_path = os.path.expanduser("~/.agate_node/")
        self.vault_path = os.path.join(self.node_path, "vault")
        self.ledger_file = os.path.join(self.vault_path, "consensus_memory.json")
        os.makedirs(self.vault_path, exist_ok=True)

    def verify_production_payload(self, raw_bytes: bytes) -> bool:
        """Fail closed unless the 380-byte AGATE company/node header authenticates."""
        if not isinstance(raw_bytes, bytes) or len(raw_bytes) != 380:
            print("[SECURITY ALERT] AGATE header must be exactly 380 bytes.")
            return False
        try:
            header = raw_bytes.decode("ascii", errors="strict")
            key_hex = os.environ["AGATE_NODE_HMAC_KEY"]
            key_id = os.environ["AGATE_NODE_KEY_ID"]
            company = os.environ["AGATE_COMPANY_NAME"]
            node_id = os.environ["AGATE_NODE_ID"]
            max_age = int(os.environ.get("AGATE_HEADER_MAX_AGE_SECONDS", "120"))
            if len(key_hex) != 64:
                raise HeaderError("AGATE_NODE_HMAC_KEY must be 32 bytes encoded as 64 hex characters.")
            key = bytes.fromhex(key_hex)
            verify_header(
                header,
                key_lookup={key_id: key},
                expected_company=company,
                expected_node=node_id,
                max_age_seconds=max_age,
            )
            return True
        except (KeyError, ValueError, HeaderError) as exc:
            print(f"[SECURITY ALERT] AGATE identity verification failed: {exc}")
            return False

    def log_to_ledger(self, operational_data: dict):
        timestamp = time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime())
        log_entry = {
            "timestamp": timestamp,
            "status": "SECURITY_EVENT",
            "payload": operational_data,
        }
        try:
            if os.path.exists(self.ledger_file):
                with open(self.ledger_file, "r", encoding="utf-8") as handle:
                    ledger = json.load(handle)
            else:
                ledger = []
            if not isinstance(ledger, list):
                raise ValueError("Ledger root must be a JSON array.")
            ledger.append(log_entry)
            temporary = self.ledger_file + ".tmp"
            with open(temporary, "w", encoding="utf-8") as handle:
                json.dump(ledger, handle, indent=2)
                handle.flush()
                os.fsync(handle.fileno())
            os.replace(temporary, self.ledger_file)
        except Exception as exc:
            # A failed audit write must not be represented as a successful commit.
            print(f"[CRITICAL] Audit ledger write failed: {exc}")
            raise

    def execute_sovereign_routing(self, raw_header_bytes: bytes, command_payload: dict):
        if not self.verify_production_payload(raw_header_bytes):
            self.log_to_ledger({
                "alert": "Unauthorized execution attempt blocked.",
                "passed_bytes": len(raw_header_bytes) if isinstance(raw_header_bytes, bytes) else None,
            })
            return {"status": "BLOCKED", "reason": "AGATE identity verification failed"}

        execution_result = {
            "node_routing": "LOCAL_PRODUCTION_NODE_LOOPBACK",
            "action": command_payload.get("action", "IDLE"),
            "header_checksum": hashlib.sha256(raw_header_bytes).hexdigest(),
        }
        self.log_to_ledger(execution_result)
        return {"status": "AUTHORIZED", "result": execution_result}


if __name__ == "__main__":
    print(
        "AGATE production entry point: configure the node-specific secret "
        "environment and call execute_sovereign_routing with a signed 380-byte header."
    )
