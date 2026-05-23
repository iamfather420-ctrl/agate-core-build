#!/bin/bash
echo "=========================================================="
echo " Fixing Ubuntu and Starting Safe Build                    "
echo "=========================================================="

# 1. Fix broken packages inside Proot
proot-distro login ubuntu -- bash -c "dpkg --configure -a && apt --fix-broken install -y"

# 2. Setup build command with CPU limits to prevent crashes
BUILD_CMDS="apt update && apt install -y sudo git zip unzip openjdk-17-jdk python3-pip autoconf libtool pkg-config zlib1g-dev libncurses-dev libtinfo-dev cmake libffi-dev libssl-dev build-essential ccache && pip3 install --break-system-packages buildozer cython virtualenv && cd /data/data/com.termux/files/home/agate-core-build && export CPU_COUNT=1 && export MAKEFLAGS='-j1' && yes | buildozer android debug"

# 3. Execute build inside Proot
proot-distro login ubuntu -- bash -c "$BUILD_CMDS"
