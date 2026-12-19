#!/usr/bin/env bash
# Build asman_<version>_all.deb  —  usage: ./build-deb.sh
set -euo pipefail
cd "$(dirname "$0")"
VERSION="${1:-$(grep '^Version:' packaging/control | awk '{print $2}')}"
B=build/pkg
rm -rf build && mkdir -p "$B/DEBIAN" "$B/usr/bin" "$B/usr/share/asman" "$B/usr/share/applications"
for z in 512 256 128 48; do
  mkdir -p "$B/usr/share/icons/hicolor/${z}x${z}/apps"
  cp "packaging/icons/asman-$z.png" "$B/usr/share/icons/hicolor/${z}x${z}/apps/asman.png"
done
cp -r src/main.py src/icon.png src/www "$B/usr/share/asman/"
sed "s/^Version:.*/Version: $VERSION/" packaging/control > "$B/DEBIAN/control"
cp packaging/org.asman.Weather.desktop "$B/usr/share/applications/"
printf '#!/bin/sh\nexec python3 /usr/share/asman/main.py "$@"\n' > "$B/usr/bin/asman"
chmod 755 "$B/usr/bin/asman" "$B/usr/share/asman/main.py"
mkdir -p dist
dpkg-deb --build --root-owner-group "$B" "dist/asman_${VERSION}_all.deb"
echo "OK -> dist/asman_${VERSION}_all.deb"
