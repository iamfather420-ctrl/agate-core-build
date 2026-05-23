#!/usr/bin/env bash
set -e
echo "=== [1/4] INJECTING GRADLE CONFIGURATION ==="
mkdir -p app/src/main/assets app/src/main/java
cat << 'GRADLE_EOF' > app/build.gradle
android {
    sourceSets {
        main {
            assets.srcDirs = ['src/main/assets', '../consensus-vault']
            java.srcDirs = ['src/main/java', '../os-core']
        }
    }
}
GRADLE_EOF
echo "=== [2/4] SYNCHRONIZING TERMUX ENVIRONMENT ==="
if [ -d "$HOME/.agate_node" ]; then
    cp -r app "$HOME/.agate_node/" 2>/dev/null || true
fi
echo "=== [3/4] ENFORCING FORENSIC GIT SYNC ==="
git add app/build.gradle sync_parity.sh
if ! git diff-index --quiet HEAD; then
    git commit -m "[SolveX] Forensic Override: Gradle mapping and 3-way sync parity" || true
fi
echo "=== [4/4] ALIGNING ORIGIN REPOSITORY ==="
git merge --abort >/dev/null 2>&1 || true
git rebase --abort >/dev/null 2>&1 || true
git pull origin main --rebase || git rebase --abort
git push origin main --force
