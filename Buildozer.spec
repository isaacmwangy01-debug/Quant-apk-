*BUILDOZER*
[app]
title = Quant Master
package.name = quantmaster
package.domain = org.bonnie
source.dir = .
source.include_exts = py,png,jpg,json
version = 5.7
requirements = python3==3.11.5,hostpython3==3.11.5,kivy==2.3.0,pillow,android,pyjnius
orientation = portrait
fullscreen = 0
p4a.branch = v2024.01.21
android.ndk = 25b
android.permissions = INTERNET,READ_EXTERNAL_STORAGE,WRITE_EXTERNAL_STORAGE
android.api = 34
android.minapi = 24
android.archs = arm64-v8a
android.accept_sdk_license = True
android.extra_manifest_application_arguments = ./cleartext.xml

[buildozer]
log_level = 2
warn_on_root = 0
