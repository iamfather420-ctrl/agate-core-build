#!/bin/bash
# Termux script to bypass PEP-668 and run buildozer

echo "=========================================================="
echo " Installing Buildozer in Ubuntu Proot...                  "
echo "=========================================================="
proot-distro login ubuntu -- bash -c "export PIP_BREAK_SYSTEM_PACKAGES=1 && pip3 install --upgrade cython virtualenv buildozer"

echo "=========================================================="
echo " Running Buildozer...                                     "
echo "=========================================================="
proot-distro login ubuntu -- bash -c "export PIP_BREAK_SYSTEM_PACKAGES=1 && cd /data/data/com.termux/files/home/agate-core-build && export CPU_COUNT=1 && export MAKEFLAGS='-j1' && yes | buildozer android debug"
