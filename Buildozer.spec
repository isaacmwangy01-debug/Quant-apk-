[app]
title = Quant Master
package.name = quantmaster
package.domain = com.quantmaster.app
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,xml
version = 1.0
requirements = python3,kivy,pyjnius,certifi
orientation = portrait
fullscreen = 0
android.permissions = INTERNET
android.api = 34
android.minapi = 24
android.ndk = 25b
android.archs = arm64-v8a, armeabi-v7a
android.enable_androidx = True
android.manifest.application_attributes = android:usesCleartextTraffic="true"
p4a.branch = master

[buildozer]
log_level = 2
warn_on_root = 1
