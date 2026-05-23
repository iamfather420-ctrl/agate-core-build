#!/usr/bin/env bash
echo "[INFO] Starting Autonomous Agates Provider Network Daemon..."
while true; do
    # Run the core orchestration engine
    python3 ~/.agate_node/core/ai_os.py > /dev/null 2>&1
    
    # Rest for 5 minutes before the next network audit sweep
    sleep 300
done
