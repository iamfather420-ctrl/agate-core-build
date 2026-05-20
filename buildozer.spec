[app]

# (str) Title of your application
title = Agate Core Console

# (str) Package name
package.name = agatecore

# (str) Package domain (needed for android packaging)
package.domain = org.solvex

# (str) Source code where the main.py lives
# Based on your GitHub structure, this points to your app directory
source.dir = app

# (list) Source files to include (let empty to include all the files)
source.include_exts = py,png,jpg,kv,atlas,json,sh,txt

# (str) Application versioning
version = 1.0.0

# (list) Application requirements
# Add any other python dependencies your main.py needs here
requirements = python3,kivy

# (str) Supported orientation (one of landscape, sensorLandscape, portrait or all)
orientation = portrait

#
# --- Android specific ---
#

# (bool) Indicate if the application should be fullscreen or not
fullscreen = 0

# (list) Permissions required by your app
android.permissions = INTERNET, WAKE_LOCK

# (int) Target Android API, should be as high as possible.
android.api = 33

# (int) Minimum API your APK / AAB will support.
android.minapi = 21

# (bool) Automatically accept Android SDK licenses (Critical for Headless GitHub Actions)
android.accept_sdk_license = True

# (str) python-for-android branch to use, default to master
p4a.branch = master


[buildozer]

# (int) Log level (0 = error only, 1 = info, 2 = debug (with command output))
log_level = 2

# (int) Display warning if buildozer is run as root (0 = False, 1 = True)
warn_on_root = 1
