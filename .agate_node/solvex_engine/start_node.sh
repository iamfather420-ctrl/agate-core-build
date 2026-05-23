#!/usr/bin/env bash
pkg update -y && pkg install python -y
pip install -r requirements.txt

SETTINGS_FILE=~/.agate_node/vault/system_node_settings.json
if [ -f "$SETTINGS_FILE" ]; then
    echo "[+] Loading your personal settings and integration keys..."
    export STRIPE_LIVE_KEY=$(python -c 'import json; print(json.load(open("'"$SETTINGS_FILE"'"))["integrations"]["stripe_live_key"])')
    export SOLVEX_MASTER_NODE_KEY=$(python -c 'import json; print(json.load(open("'"$SETTINGS_FILE"'"))["integrations"]["solvex_master_node_key"])')
else
    echo "[!] No custom JSON loaded: Defaulting to factory limits."
fi

nohup uvicorn app.main:app --host 127.0.0.1 --port 8000 > solvex_api.log 2>&1 &
sleep 2
python protocols/mmtai_router.py

echo "[+] Airgapped Node Online. (PID: $!)"
