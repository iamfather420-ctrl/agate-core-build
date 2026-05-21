#!/bin/bash
echo "Configuring pip to bypass PEP 668 in Ubuntu Proot..."

cat << 'INNER_EOF' > /tmp/setup_pip.sh
mkdir -p ~/.config/pip
echo "[global]" > ~/.config/pip/pip.conf
echo "break-system-packages = true" >> ~/.config/pip/pip.conf
INNER_EOF

chmod +x /tmp/setup_pip.sh
proot-distro login ubuntu -- bash -c "/tmp/setup_pip.sh"

echo "Attempting to run Buildozer..."
proot-distro login ubuntu -- bash -c "cd ~/agate-core-build && export PIP_BREAK_SYSTEM_PACKAGES=1 && export CPU_COUNT=1 && export MAKEFLAGS='-j1' && yes | buildozer android debug"
