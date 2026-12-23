"""Rebuild the Week 02 student ZIP from the lab guides and their linked images."""

import re
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from check_lab3_gifs import check_lab3

ROOT = Path(__file__).resolve().parents[1]
LABS = ("00_LAB1", "01_LAB2", "02_LAB3", "03_LAB4")
WEB = "https://github.com/Tuchsanai/Master_MLOps/blob/main/"
START = """# Week 02 · คู่มือแล็บ Git สำหรับงาน MLOps

[อ่านบทเรียนและตรวจผล LAB 1–4](README.md) · [เปิดสไลด์ HTML 64 หน้า](Week02_Git_Slides.html) ในเบราว์เซอร์ กด O เพื่อดูสารบัญและ N เพื่อเปิดคำอธิบายผู้สอน

เปิดโฟลเดอร์ที่แตกไฟล์แล้วด้วย VS Code เปิดไฟล์ Markdown แล้วกด `Ctrl+Shift+V` เพื่อดูภาพและตาราง
เก็บโฟลเดอร์ `assets` และ `images` ไว้ตำแหน่งเดิมเพื่อให้ภาพแสดงครบ

| เรียนตามลำดับ | ก่อนเริ่ม | เมื่อจบ |
|---|---|---|
| [LAB 1 · Git ในเครื่อง](00_LAB1/README.md) | ใช้ Terminal ใน devtools | สร้าง git-local และตรวจประวัติ 5 commit บน main |
| [LAB 2 · โคลน Private repository ลงใน devtools](01_LAB2/README.md) | เตรียมบัญชีฝึกและ devtools | โคลนสองวิธี ตรวจ git status และเทียบ git log กับ GitHub |
| [LAB 3 · .gitignore และ push](02_LAB3/README.md) | สร้าง Private repo ว่างและเก็บ HTTPS URL | ส่ง 3 commit แล้วตรวจว่าไฟล์ที่ Git ข้ามไม่ขึ้น GitHub |
| [LAB 4 · รับงานจากเพื่อน](03_LAB4/README.md) | เปิด [เรื่องของมินกับพลอย](Week02_Git_Slides.html#60) แล้ว[ดาวน์โหลด iris-starter.zip จาก GitHub](https://github.com/Tuchsanai/Master_MLOps/raw/refs/heads/main/week02/03_LAB4/iris-starter.zip) | สร้าง Private repo `Iris-demo` และอัปโหลด 3 ไฟล์ตาม[คู่มือขั้นที่ 1–3](03_LAB4/README.md#new) จากนั้น [เข้า SSH](03_LAB4/README.md#part1) เพื่อทดสอบ v3 ก่อน merge และรับ v4 ด้วย pull |

อ่านคู่มือและดู GIF ได้โดยไม่ต้องต่ออินเทอร์เน็ต ส่วนการใช้ GitHub และเปิดลิงก์ภายนอกต้องออนไลน์
ทำงานใน `/workspace` ตามโฟลเดอร์ของแต่ละแล็บ สำหรับ LAB 4 ให้ใช้บัญชีเดียว เปิด SSH สองหน้าต่าง แยกโฟลเดอร์ `min` และ `ploy`
ห้ามใส่ token ในไฟล์ ภาพ หรือข้อความที่ใช้ส่งงาน
"""


def build():
    check_lab3(ROOT / "02_LAB3")
    overview = (ROOT / "README.md").read_text(encoding="utf-8")
    overview = re.sub(
        r"^.*\(assets/week02-labs\.zip\).*$",
        "[กลับไปหน้าเริ่มต้น](START.md)",
        overview,
        flags=re.M,
    )
    files = {
        "Week02_Git_Slides.html": (ROOT / "Week02_Git_Slides.html").read_bytes(),
        "START.md": START.encode(),
        "README.md": overview.encode(),
    }
    for lab in LABS:
        guide = (ROOT / lab / "README.md").read_text(encoding="utf-8")
        guide = re.sub(r"^\*\*เลือกวิธีเรียน\*\*.*$", "[กลับไปหน้ารวมแล็บ](../START.md)", guide, flags=re.M)
        guide = guide.replace("(../../week", f"({WEB}week")
        files[f"{lab}/README.md"] = guide.encode()
        for link in re.findall(r"!\[[^\]]*\]\(([^)]+)\)", guide):
            image = (ROOT / lab / link).resolve()
            if image.parent not in (ROOT / lab / "images", ROOT / "assets") or image.suffix not in (".png", ".gif"):
                raise ValueError(f"Unexpected image in {lab}: {link}")
            files[image.relative_to(ROOT).as_posix()] = image.read_bytes()

    for name in ("ssh-results.txt", "iris-starter.zip", "iris-starter/README.md", "iris-starter/iris.py", "iris-starter/petals.csv"):
        rel = f"03_LAB4/{name}"
        files[rel] = (ROOT / rel).read_bytes()

    # Fixed timestamps keep unchanged guides byte-identical across rebuilds.
    with ZipFile(ROOT / "assets/week02-labs.zip", "w") as archive:
        for name, content in sorted(files.items()):
            archive.writestr(ZipInfo(name), content, compress_type=ZIP_DEFLATED)


if __name__ == "__main__":
    build()
