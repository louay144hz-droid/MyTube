[app]
title = MyTube
package.name = mytube
package.domain = org.mytube

source.dir = .
source.include_exts = py,png,jpg,jpeg,kv

version = 1.0

requirements = python3,kivy,yt-dlp,ffpyplayer

orientation = portrait

fullscreen = 0

android.permissions = INTERNET

[buildozer]
log_level = 2
warn_on_root = 1
