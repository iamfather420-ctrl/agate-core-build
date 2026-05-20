[app]
title = Agate-C
package.name = agatec
package.domain = org.agate.sovereign
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 0.1

[buildozer]
log_level = 2
warn_on_root = 1

[app:android]
android.api = 34
android.ndk = 25b
android.accept_sdk_license = True
# Required for CI/CD parity in GitHub Actions
android.gradle_dependencies = 

1
