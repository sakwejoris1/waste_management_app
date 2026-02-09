[app]
title = WasteManagement
package.name = wastemanagement
package.domain = org.jovi

source.dir = .
source.include_exts = py,kv,png,jpg,jpeg,ttf,atlas,json

version = 0.1

requirements = python3==3.10.12,kivy,cython

orientation = portrait
fullscreen = 1


# ---------- Android ----------

android.permissions = INTERNET,ACCESS_FINE_LOCATION,ACCESS_COARSE_LOCATION,CAMERA

android.api = 33
android.minapi = 21

# TEMP: build one arch to avoid git download failures
android.archs = arm64-v8a

android.allow_backup = True
android.copy_libs = 1

android.debug_artifact = apk


# ---------- Buildozer ----------

[buildozer]
log_level = 2
warn_on_root = 1


# ---------- Python for Android ----------

[p4a]
bootstrap = sdl2


# ---------- iOS ----------

[ios]
codesign.allowed = false
