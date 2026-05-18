#!/bin/bash
# Project Agate - Ghost Recorder Initialization Script
# Primary Node Location: ~/.agate_node/

VAULT_DIR="$HOME/.agate_node/vault"
LEDGER_FILE="$VAULT_DIR/consensus_memory.json"
HANDSHAKE_FILE="$VAULT_DIR/ai_handshake.txt"

# Ensure the core directories exist
mkdir -p "$VAULT_DIR"

echo "Checking Project Agate local node status..."

# Audit local handshake parity
if [ -f "$HANDSHAKE_FILE" ]; then
    echo "[Fact] Handshake file located."
    cat "$HANDSHAKE_FILE"
else
    echo "[Warning] Handshake file missing. Awaiting 380-character header injection."
fi

# Verify ledger state
if [ -f "$LEDGER_FILE" ]; then
    echo "[Fact] Forensic Ledger state found."
else
    echo "[Warning] consensus_memory.json not detected."
fi

