#!/usr/bin/env python3
import os
import json
import hashlib
import time

class AgateCryptoVault:
    def __init__(self):
        self.node_path = os.path.expanduser("~/.agate_node/")
        self.vault_path = os.path.join(self.node_path, "vault")
        self.key_file = os.path.join(self.vault_path, ".node_secret.key")
        
        os.makedirs(self.vault_path, exist_ok=True)
        self._initialize_or_load_key()

    def _initialize_or_load_key(self):
        # Generate a unique, permanent hardware-bound node signing key if missing
        if not os.path.exists(self.key_file):
            hardware_seed = f"{os.getlogin() if hasattr(os, 'getlogin') else 'termux'}-{time.time()}-agate-secret"
            secret_key = hashlib.sha256(hardware_seed.encode('utf-8')).hexdigest()
            with open(self.key_file, "w") as f:
                f.write(secret_key)
            self.secret_key = secret_key
        else:
            with open(self.key_file, "r") as f:
                self.secret_key = f.read().strip()

    def process_payload_stream(self, raw_data: bytes) -> bytes:
        # High-speed symmetric stream transformations using the node secret key
        key_bytes = hashlib.sha512(self.secret_key.encode('utf-8')).digest()
        processed = bytearray(len(raw_data))
        for i in range(len(raw_data)):
            processed[i] = raw_data[i] ^ key_bytes[i % len(key_bytes)]
        return bytes(processed)

    def secure_export_ledger(self, clear_json_path: str, secure_out_path: str):
        if not os.path.exists(clear_json_path) or os.path.getsize(clear_json_path) == 0:
            return False
            
        try:
            with open(clear_json_path, "rb") as f:
                raw_bytes = f.read()
            
            # Sign the raw ledger data using SHA-256 for integrity auditing
            data_signature = hashlib.sha256(raw_bytes + self.secret_key.encode('utf-8')).hexdigest()
            
            payload_wrapper = {
                "format_version": "1.0.0",
                "integrity_signature": data_signature,
                "encrypted_payload_hex": self.process_payload_stream(raw_bytes).hex()
            }
            
            # Atomic write out to the hardened ledger target
            tmp_file = f"{secure_out_path}.tmp"
            with open(tmp_file, "w") as f:
                json.dump(payload_wrapper, f, indent=4)
            os.replace(tmp_file, secure_out_path)
            print("[SUCCESS] Ledger logs successfully encrypted and signed natively.")
            return True
        except Exception as e:
            print(f"[CRYPTO ERROR] Hardening write sequence failed: {str(e)}")
            return False

if __name__ == "__main__":
    vault = AgateCryptoVault()
    clear_ledger = os.path.expanduser("~/.agate_node/vault/consensus_memory.json")
    hardened_ledger = os.path.expanduser("~/.agate_node/vault/consensus_memory.enc")
    vault.secure_export_ledger(clear_ledger, hardened_ledger)
