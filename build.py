"""Build a versioned plugin and release.cfg. Run in the source directory."""
from configparser import ConfigParser
from pathlib import Path
import re
import zipfile

cfg = ConfigParser()
cfg.read("plugin.cfg")
version = cfg["PLUGIN"]["VERSION"]
if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version):
    raise ValueError(version)
name = f"open3e-loxberry-{version}.zip"
root = cfg["AUTOUPDATE"]["RELEASECFG"].rsplit("/", 1)[0]
paths = ["plugin.cfg", "preupgrade.sh", "postroot.sh", "README.md", "apt/open3e",
         "webfrontend/htmlauth/index.php", "uninstall/postroot.sh",
         "bin/open3e-discover.sh", "bin/open3e-run.sh", "bin/grid680.py",
         "bin/prepare-can.sh", "icons/icon.svg"]
paths += [f"icons/icon_{n}.png" for n in (64,128,256,512)]
with zipfile.ZipFile(name, "w") as archive:
    for path in paths:
        content = Path(path).read_bytes()
        if not path.endswith(".png"):
            content = content.replace(b"\r\n", b"\n")
        entry = zipfile.ZipInfo(path)
        entry.create_system = 3
        entry.external_attr = (0o100755 if path.endswith(".sh") else 0o100644) << 16
        archive.writestr(entry, content, compress_type=zipfile.ZIP_DEFLATED)
Path("release.cfg").write_text(
    f"[AUTOUPDATE]\nVERSION={version}\nARCHIVEURL={root}/{name}\n"
    f"INFOURL={cfg['PLUGIN']['WEBSITE']}\n", encoding="utf-8")
