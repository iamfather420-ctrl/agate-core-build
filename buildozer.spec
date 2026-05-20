[app]

# (str) Title of your application
title = Agate Core

# (str) Package name
package.name = agatecore

# (str) Package domain (needed for android/ios packaging)
package.domain = org.solvex

# (str) Source code where the main.py lives
source.dir = .

# (list) Source files to include
source.include_exts = py,png,jpg,kv,atlas,sh,json,txt

# (str) Application versioning
version = 1.0.0

# (list) Application requirements 
requirements = python3,kivy,fastapi,uvicorn,pydantic

# (list) Supported orientations
orientation = portrait

# --- Android Specific Directives ---

# (bool) Indicate if the application should be fullscreen
fullscreen = 0

# (list) Permissions required for SolveX CSaaS constraints
android.permissions = INTERNET, WAKE_LOCK, READ_EXTERNAL_STORAGE, WRITE_EXTERNAL_STORAGE

# (int) Target Android API (API 33 is required for modern Android 13+ compliance)
android.api = 33

# (int) Minimum API your APK will support
android.minapi = 21

# (bool) Automatically accept SDK license agreements (CRITICAL FOR GITHUB/TERMUX PIPELINE)
android.accept_sdk_license = True

# (bool) Skip updating Android SDK to prevent network timeouts during build
android.skip_update = False

# (list) The Android architectures to build for
android.archs = arm64-v8a

# (bool) Enables Android auto backups
android.allow_backup = True

[buildozer]

# (int) Log level (0 = error only, 1 = info, 2 = debug with command output)
log_level = 2

# (int) Display warning if buildozer is run as root (Termux safety)
warn_on_root = 0

# (str) python-for-android branch to use (Forced to master to resolve Gradle failures)
p4a.branch = master
