#!/bin/bash
# ==============================================================================
# SOLVEX PIPELINE: SINGLE-SCRIPT PUSH UTILITY
# ==============================================================================

# Use provided argument as commit message, or default to standard message
COMMIT_MSG=${1:-"[SolveX Forensic Phase] Automated Ledger & Node Update"}

echo "[*] Staging all modified files..."
git add -A

echo "[*] Committing to local ledger..."
git commit -m "$COMMIT_MSG"

echo "[*] Enforcing sync with remote origin (main)..."
git push origin main

echo "[+] Sync Complete. Check GitHub Actions for build status."
