
[app]
title = SolveX Node
package.name = solvexnode
package.domain = org.solvex

source.dir = app
source.include_exts = py,png,jpg,kv,atlas,json

version = 1.0.0

# REMOVED cryptography - causes compilation issues on Android
requirements = python3.11,kivy,fastapi,uvicorn,pydantic,python-multipart

orientation = portrait
fullscreen = 0

android.api = 33
android.minapi = 24
android.archs = arm64-v8a, armeabi-v7a

android.accept_sdk_license = True
android.skip_update = False

android.permissions = INTERNET, WRITE_EXTERNAL_STORAGE, READ_EXTERNAL_STORAGE

p4a.branch = master

[buildozer]
log_level = 2
warn_on_root = 0
