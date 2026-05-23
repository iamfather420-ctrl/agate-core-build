#!/usr/bin/env bash
set -e
TERMUX_NODE="$HOME/.agate_node"
WORKSPACE_DIR="$(pwd)"
echo "=== [1/3] VERIFYING TERMUX NODE PARITY ==="
if [ -d "$TERMUX_NODE" ]; then
    if [ -d "$TERMUX_NODE/vault" ]; then
        mkdir -p "$WORKSPACE_DIR/consensus-vault"
        cp -rf "$TERMUX_NODE/vault/"* "$WORKSPACE_DIR/consensus-vault/" 2>/dev/null || true
    fi
    if [ -d "$TERMUX_NODE/core" ]; then
        mkdir -p "$WORKSPACE_DIR/os-core"
        cp -rf "$TERMUX_NODE/core/"* "$WORKSPACE_DIR/os-core/" 2>/dev/null || true
    fi
    if [ -d "$TERMUX_NODE/pipeline" ]; then
        mkdir -p "$WORKSPACE_DIR/security-pipeline"
        cp -rf "$TERMUX_NODE/pipeline/"* "$WORKSPACE_DIR/security-pipeline/" 2>/dev/null || true
    fi
fi
echo "=== [2/3] RESOLVING PENDING GIT STATES ==="
git merge --abort >/dev/null 2>&1 || true
git rebase --abort >/dev/null 2>&1 || true
git fetch origin
echo "=== [3/3] ENFORCING FORENSIC GITHUB PUSH ==="
git add -A
if ! git diff-index --quiet HEAD; then
    git commit -m "[SolveX] Forensic Override: 3-way parity sync (Termux -> Local -> GitHub)" || true
fi
if ! git pull origin main --rebase; then
    git rebase --abort >/dev/null 2>&1 || true
fi
git push origin main --force
echo "[SUCCESS] Project Agate 3-Way Sync Complete."
