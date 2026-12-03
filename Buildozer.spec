[app]
title = Quant Master v5.2
package.name = quantmaster
package.domain = org.quantmaster
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 5.2
requirements = python3,kivy,pyjnius,android,openssl
orientation = portrait
fullscreen = 0
android.permissions = INTERNET,READ_MEDIA_IMAGES,READ_MEDIA_VIDEO,READ_MEDIA_AUDIO
android.api = 35
android.minapi = 21
android.ndk = 28c
android.accept_sdk_license = True
android.archs = arm64-v8a
p4a.branch = develop
android.add_resources = res/xml/network_security_config.xml
android.manifest.application_arguments = 
[buildozer]
log_level = 2
warn_on_root = 1
