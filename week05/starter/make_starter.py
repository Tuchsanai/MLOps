"""Pack src/ into digit8-lab.tar.gz, the file that LAB 1 downloads.  python make_starter.py

Owner root and mode 644 on purpose: with a Windows owner Git stops with "dubious ownership", and an execute bit
breaks the messages of DVC.
"""
import io
import os
import tarfile

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "src")
with tarfile.open(os.path.join(HERE, "digit8-lab.tar.gz"), "w:gz") as tar:
    for folder in ("digit8-lab", "digit8-lab/min"):
        info = tarfile.TarInfo(folder)
        info.type, info.mode, info.mtime = tarfile.DIRTYPE, 0o755, 1798768800
        tar.addfile(info)
    for root, folders, files in os.walk(SRC):
        folders.sort()
        for name in sorted(files):
            path = os.path.join(root, name)
            data = open(path, "rb").read().replace(b"\r\n", b"\n")
            info = tarfile.TarInfo("digit8-lab/" + os.path.relpath(path, SRC).replace(os.sep, "/"))
            info.size, info.mode, info.mtime = len(data), 0o644, 1798768800
            tar.addfile(info, io.BytesIO(data))
            print(info.name, info.size)
