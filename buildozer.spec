[app]
title = Nao Encoste
package.name = naoencoste
package.domain = org.jogo
version = 1.0

source.dir = .
source.include_exts = py,png,wav

requirements = python3,pygame==2.5.2

orientation = landscape
fullscreen = 1

android.permissions = VIBRATE
android.api = 33
android.ndk_api = 21

[buildozer]
log_level = 2
