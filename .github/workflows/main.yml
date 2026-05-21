[app]
title = SolveX Node
package.name = solvexnode
package.domain = org.solvex

# CRITICAL: Pointing to your app folder where main.py lives
source.dir = app
source.include_exts = py,png,jpg,kv,atlas,json

version = 1.0.0

# Your Python App Dependencies
# Use python3.11 instead of python3 to avoid compatibility issues with cryptography
requirements = python3.11,kivy,fastapi,uvicorn,pydantic,cryptography,python-multipart

orientation = portrait
fullscreen = 0

# Android OS Requirements
android.api = 33
android.minapi = 24
android.archs = arm64-v8a, armeabi-v7a

# Hard-accept all licenses so it doesn't crash on GitHub
android.accept_sdk_license = True
android.skip_update = False

# Permissions required for your consensus ledger and API
android.permissions = INTERNET, WRITE_EXTERNAL_STORAGE, READ_EXTERNAL_STORAGE

p4a.branch = master

[buildozer]
log_level = 2
warn_on_root = 0
