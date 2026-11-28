#!/usr/bin/env python3
"""Build the Kodi repository: zips every add-on in src/ into repo/zips and writes addons.xml + md5.

Usage: python3 tools/build_repo.py
The wizard gets a bundled copy of skin.mybuild (offline fallback) at build time.
"""
import hashlib
import os
import re
import shutil
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "src")
OUT = os.path.join(ROOT, "repo")
SKIP = ("__pycache__", ".pyc", ".DS_Store")


def version_of(path):
    xml = open(os.path.join(path, "addon.xml"), encoding="utf-8").read()
    return re.search(r'<addon[^>]*\sversion="([^"]+)"', xml).group(1), xml


def zip_addon(addon_id, path, extra=None):
    ver, _ = version_of(path)
    dest = os.path.join(OUT, "zips", addon_id)
    shutil.rmtree(dest, ignore_errors=True)
    os.makedirs(dest)
    zpath = os.path.join(dest, "%s-%s.zip" % (addon_id, ver))
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for base, dirs, files in os.walk(path):
            dirs[:] = [d for d in dirs if d not in SKIP]
            for f in files:
                if f.endswith(SKIP):
                    continue
                full = os.path.join(base, f)
                z.write(full, os.path.join(addon_id, os.path.relpath(full, path)))
        for arc_prefix, extra_path in (extra or []):
            for base, dirs, files in os.walk(extra_path):
                dirs[:] = [d for d in dirs if d not in SKIP]
                for f in files:
                    full = os.path.join(base, f)
                    z.write(full, os.path.join(addon_id, arc_prefix, os.path.relpath(full, extra_path)))
    for asset in ("icon.png", "resources/icon.png", "resources/fanart.jpg"):
        if os.path.exists(os.path.join(path, asset)):
            os.makedirs(os.path.join(dest, os.path.dirname(asset)), exist_ok=True)
            shutil.copy(os.path.join(path, asset), os.path.join(dest, asset))
    return zpath


def main():
    os.makedirs(OUT, exist_ok=True)
    parts = []
    for addon_id in sorted(os.listdir(SRC)):
        path = os.path.join(SRC, addon_id)
        if not os.path.isfile(os.path.join(path, "addon.xml")):
            continue
        extra = None
        if addon_id == "plugin.program.mybuild.wizard":
            extra = [("resources/skin.mybuild", os.path.join(SRC, "skin.mybuild"))]
        z = zip_addon(addon_id, path, extra)
        _, xml = version_of(path)
        xml = re.sub(r"<\?xml[^>]*\?>", "", xml).strip()
        parts.append(xml)
        print("built", os.path.relpath(z, ROOT))
    addons = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<addons>\n' + "\n\n".join(parts) + "\n</addons>\n"
    open(os.path.join(OUT, "addons.xml"), "w", encoding="utf-8").write(addons)
    md5 = hashlib.md5(addons.encode("utf-8")).hexdigest()
    open(os.path.join(OUT, "addons.xml.md5"), "w").write(md5)
    # copy repository zip to root for easy first install
    rz = [f for f in os.listdir(os.path.join(OUT, "zips", "repository.mybuild")) if f.endswith(".zip")][0]
    shutil.copy(os.path.join(OUT, "zips", "repository.mybuild", rz), os.path.join(ROOT, rz))
    print("addons.xml md5", md5)


if __name__ == "__main__":
    main()
