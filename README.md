# HEXMask Static source

Essential 2.0 is the free gray variant of [HEXMask Cursors](https://store.kde.org/p/2376980/), original artwork by HexMask. This repository contains editable, lossless PNG frames and exact cursor tables for the Free Static Linux and Windows downloads. It does not contain the paid Animated editions, original editable masters, or internal tooling. In the Linux Free Static edition, Wait and Progress retain their short loops; the Windows export is static.

## Rebuild

Install Python 3 and Pillow (Fedora: `sudo dnf install python3-pillow`; other systems: install Pillow in a Python virtual environment). Run:

```sh
python3 build.py essential build-essential --verify
```

The output folder must not already exist. The builder recreates the files inside the existing Linux and Windows downloads, not their outer compression metadata. With `--verify`, all 150 files must match the original distributed SHA-256 hashes. The resulting files live in `build-essential/linux` and `build-essential/windows`. To make an edited build, omit `--verify` and keep each frame's dimensions unchanged.

The manifests associate each cursor name with a sequence of PNG frames, original dimensions, hotspot, and delay fields. Identical pixel frames share one PNG. The Linux PNG channels retain Xcursor's premultiplied RGB values for exact round trips; don't premultiply them twice. Windows DIB orientation and transparency masks are replayed from the static export tables. Paths are relative. Only the source contained here is needed to rebuild.

## Attribution and scope

Artwork copyright 2026 HexMask, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See [LICENSE](LICENSE); keep the attribution and identify changes to the artwork. The rights and licensing of other HexMask materials are unchanged.
