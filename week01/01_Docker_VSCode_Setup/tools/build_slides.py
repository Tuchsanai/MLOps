#!/usr/bin/env python3
"""สร้าง Docker_VSCode_Devtools_Slides.html ของบทนี้ (สไตล์เดียวกับสไลด์ของวิชา DL-FOR-COMPUTER-VISION)

  python tools/build_slides.py            (รันจากโฟลเดอร์ของบท)

เนื้อหาเรียบเรียงจาก README.md · ภาพทั้งหมดอยู่ใน assets/ · เครื่องมือเรนเดอร์: tools/slides_engine.py
หลักของหน้า: 1 สไลด์ = 1 ประเด็น · ภาพอยู่ซ้าย ขั้นตอนเรียงเลขอยู่ขวา · ไม่ใช้กล่องหรือการ์ดเรียงกัน
"""
import os
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import slides_engine as E
from slides_engine import CTX, add, explain, md, note

S = E.slide
OUT, TITLE = "Docker_VSCode_Devtools_Slides.html", "MLOps สัปดาห์ที่ 1 · เตรียมสภาพแวดล้อมด้วย Docker และ VS Code"
A = "assets/"

# สไตล์เสริมชุดเดียวกับสไลด์ต้นแบบ: พื้นเรียบ ตารางเส้นบาง ภาพไม่มีเงา โค้ดขอบเหลี่ยม
E.CSS += r"""
.tag{margin-left:auto;color:#52677e;font:500 15px var(--mono)}
.hd{border-bottom:1px solid #c4d1da}.slide:not(.cover):not(.divider){background:#fcfcfa}
.fig img,.fig.wide img{box-shadow:none;border-radius:0}
.note.eye{border:0;padding:0}.note .lbl{color:#326665}
table{border:0;border-radius:0}th{background:#e5eeef;color:#214a56}td,th{border-bottom:1px solid #c7d3d9}
tbody tr:nth-child(even) td{background:#f6f8f8}
pre.code{border-radius:0;padding-right:.8em;font-variant-ligatures:none}
.cover,.divider{background-size:cover;background-position:center}.inner .big{font-size:80px}.inner .hint:empty{display:none}
.slide:not(.cover):not(.divider){padding-bottom:74px}
.slide .tt,.inner h1,.inner .sub{text-wrap:balance}
.cap,.capline{text-wrap:pretty}
pre.code.cmd{font-size:.82em;white-space:pre-wrap;overflow-wrap:anywhere;padding-right:6.5em}
.ex .fig{flex:2.15 1 0}.ex .fig img{border:1px solid #d5dde6}
.cover .inner h1{font-size:60px;margin-top:96px}.cover .inner .sub{font-size:28px}.cover .inner{max-width:1260px}
.shot{flex:1 1 0;min-height:0;display:flex;align-items:center;justify-content:center}
.shot img{max-width:100%;max-height:100%;width:auto;height:auto;object-fit:contain;border:1px solid #d5dde6;cursor:zoom-in}
"""

# engine อ่านขนาดได้เฉพาะ PNG/JPEG จึงเพิ่มการอ่านขนาดของ GIF
_png_jpg_size = E.img_size


def _img_size(src):
    p = os.path.join(E.ROOT, src)
    if src.lower().endswith(".gif") and os.path.exists(p):
        with open(p, "rb") as f:
            d = f.read(10)
        return struct.unpack("<HH", d[6:10])
    return _png_jpg_size(src)


E.img_size = _img_size


def T(head, rows):
    return {"t": "table", "head": head, "rows": rows}


def cmd(text):
    """กล่องคำสั่งที่มีปุ่มคัดลอก"""
    return E.pre_html(text, "text", "cmd")


def shot(src, alt=""):
    return '<div class="shot">%s</div>' % E.img_tag({"t": "img", "src": src, "alt": alt})


def cap(text):
    return '<p class="cap">%s</p>' % md(text)


def cover_page():
    """หน้าปกแบบเดียวกับสไลด์ของวิชา DL-FOR-COMPUTER-VISION: ชื่อวิชา · ชื่อบท · คำโปรย · ชื่อผู้สอน"""
    raw = ('<div class="shade"></div><div class="inner">'
           '<div class="small">Machine Learning Operations (MLOps) · Week 01 · Lab</div>'
           '<h1>Reproducible Development Environment\nด้วย Docker และ VS Code</h1>'
           '<div class="sub">สร้าง container devtools เป็นสภาพแวดล้อมมาตรฐานของวิชา พร้อม JupyterLab, SSH และ MLflow</div>'
           '<div class="by" style="margin-top:28px;font-size:26px;color:#ffd58a;line-height:1.5">ผศ. ดร.ทัศนัย พลอยสุวรรณ<br>'
           '<span style="font-size:22px;color:#cfe0ff">tuchsanai@it.kmitl.ac.th</span></div>'
           '<div class="hint"> </div><div class="imgnote">ภาพจำลอง</div></div>')
    return {"raw": raw, "cls": "cover", "style": ' style="background-image:url(%sslides/cover-student.jpg)"' % A,
            "title": "Reproducible Development Environment ด้วย Docker และ VS Code", "kicker": "", "tag": "", "lead": ""}


def embed_assets(path):
    """ทำให้เป็น Single-File HTML: ฝังภาพและ GIF ทุกไฟล์เป็น Base64 เปิดได้โดยไม่ต้องมีโฟลเดอร์ assets"""
    import base64
    import re
    mime = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".gif": "image/gif"}
    page = open(path, encoding="utf-8").read()
    cache, n = {}, [0]

    def uri(rel):
        if rel not in cache:
            with open(os.path.join(E.ROOT, rel), "rb") as f:
                cache[rel] = "data:%s;base64,%s" % (mime[os.path.splitext(rel)[1].lower()], base64.b64encode(f.read()).decode("ascii"))
        n[0] += 1
        return cache[rel]

    page = re.sub('src="(assets/[^"]+)"', lambda m: 'src="%s"' % uri(m.group(1)), page)
    page = re.sub("url[(](assets/[^)]+)[)]", lambda m: "url(%s)" % uri(m.group(1)), page)
    left = re.findall('(?:src="|url[(])assets/', page)
    assert not left, "ยังมีไฟล์ที่ไม่ได้ฝัง: %d" % len(left)
    open(path, "w", encoding="utf-8", newline="\n").write(page)
    print("single-file: embedded %d references (%d files) · %.1f MB" % (n[0], len(cache), len(page.encode("utf-8")) / 1e6))


REAL = "ภาพเคลื่อนไหวจากภาพหน้าจอจริง วนซ้ำ คลิกภาพเพื่อขยาย"


def build():
    # ============================================================ เปิดเรื่อง
    CTX.update(kicker="", group="เริ่มต้น")
    add(cover_page())
    CTX.update(kicker="เรื่องที่เกิดขึ้นทุกเทอม", group="เริ่มต้น")
    add(E.fig("โค้ดชุดเดียวกัน รันได้บนเครื่องเรา แต่พังบนเครื่องเพื่อนและเครื่องผู้สอน", A + "00-story-same-code.png",
              "คืนก่อนส่งงานทุกอย่างรันได้ เช้าวันส่งเครื่องเพื่อนขึ้น error และเมื่อผู้สอนตรวจงานทั้งห้อง หลายงานก็รันไม่ผ่าน"))
    add(E.fig("ต้นเหตุคือชั้นที่อยู่ใต้โค้ดของแต่ละเครื่องไม่เหมือนกัน", A + "00-story-why-it-breaks.png",
              "ผลลัพธ์ขึ้นกับโค้ดและสภาพแวดล้อมที่รัน เพียงชั้นเดียวไม่ตรง โค้ดก็รันไม่ผ่าน (เลขเวอร์ชันเป็นตัวอย่างประกอบ)"))

    # ============================================================ ทำไมใช้ devtools
    CTX.update(kicker="ทำไมวิชา MLOps จึงใช้ container devtools", group="ทำไมใช้ devtools")
    add(explain("ทุกคนสร้าง container จาก image เดียวกัน จึงตรวจงานได้ง่าย", A + "00-same-image-same-environment.png", [
        "ผู้สอนเตรียม image `tuchsanai/devtools:2569_2` ไว้บน Docker Hub",
        "ผู้เรียนทุกคนสั่ง `docker run` จาก image นี้บนเครื่องของตัวเอง",
        "ข้างในเป็น Ubuntu และเครื่องมือรุ่นเดียวกัน คำสั่งใน LAB จึงพิมพ์ตามได้ตรงตัว",
        "ผู้สอนทำซ้ำปัญหาของผู้เรียนได้ และตรวจงานในสภาพแวดล้อมเดียวกัน"]))
    add(E.tbl("CPU สองตระกูลใช้ชื่อ image เดียว Docker เลือกแบบที่ตรงกับเครื่องให้เอง", T(
        ["เครื่องของผู้เรียน", "CPU", "แบบของ image ที่ได้"],
        [["Windows หรือ Linux ทั่วไป และ Mac รุ่น Intel", "Intel, AMD", "`linux/amd64`"],
         ["Mac ชิป Apple Silicon (M1, M2, M3 และรุ่นถัดไป)", "ARM", "`linux/arm64`"],
         ["Windows on Arm และ Linux บนเครื่อง ARM", "ARM", "`linux/arm64`"]]),
        post=note("ทั้งสองแบบสร้างจาก Dockerfile ไฟล์เดียวกัน ผู้เรียนทุกคนจึงพิมพ์คำสั่งเดียวกัน และได้เครื่องมือรุ่นเดียวกัน", label="ผลที่ได้"), tag=""))
    add(explain("devtools คือ Linux หนึ่งเครื่องที่ติดตั้งเครื่องมือของวิชาไว้แล้ว", A + "00-devtools-tools-inside.png", [
        "สร้าง container เสร็จก็ใช้ได้ทันที ไม่ต้องติดตั้งเอง",
        "**Python**, **JupyterLab**, **Git** และ **MLflow** ใช้ตั้งแต่ LAB ของสัปดาห์นี้",
        "**Docker** และ **Node.js** ใช้ใน LAB ที่ห่อโมเดลเป็นบริการและทำเว็บ",
        "ทดลองจนพัง ก็ลบ container แล้วสร้างใหม่จาก image เดิมได้"]))
    add(explain("devtools เป็นศูนย์กลางของ LAB และ Mini Project", A + "00-devtools-lab-hub.png", [
        "เครื่องของเรา (ไม่มี GPU) เข้า devtools ได้ 3 ทาง: **VS Code**, **SSH**, **Browser**",
        "บริการเบา เช่น Frontend, Model API, Database และ **MLflow** รันใน devtools",
        "งาน **Training / Inference** ที่ต้องใช้ GPU ส่งไปเครื่องที่เช่า เช่น Vast.ai",
        "**Metrics + Model** กลับมาเก็บที่ MLflow ใน devtools"]))
    add(E.tbl("เครื่องมือใน devtools ใช้ได้กับทั้ง 3 pipeline ของวิชา", T(
        ["Pipeline", "สิ่งที่ทำใน devtools"],
        [["**Build Pipeline**", "เขียนโค้ดเตรียมข้อมูลและเทรนด้วย Python เก็บเวอร์ชันด้วย Git บันทึกการทดลองและขึ้นทะเบียนโมเดลด้วย MLflow"],
         ["**Deploy Pipeline**", "ห่อโมเดลเป็น Docker image เปิดเป็น REST API และต่อกับ frontend"],
         ["**Monitoring Pipeline**", "เก็บ log และผลทำนาย แล้ววิเคราะห์ drift ด้วย Python และ JupyterLab"]]), tag=""))
    add(explain("ผู้สอน build สูตรเป็น image ผู้เรียน run image เป็น container", A + "00-dockerfile-to-devtools.png", [
        "**สูตร** อยู่ในโฟลเดอร์ `00_Devtool_Container` ไฟล์ `Dockerfile` บอกทีละขั้นว่าติดตั้งอะไร",
        "**image** ผู้สอน build แล้วเก็บไว้บน Docker Hub ในชื่อ `tuchsanai/devtools:2569_2`",
        "**container** ผู้เรียน run image นี้ ได้พื้นที่ทำงานของตัวเองชื่อ `devtools`",
        "ไฟล์ใน container อยู่ได้ตราบที่ยังไม่ลบ container"]))

    # ============================================================ ลำดับของ LAB
    CTX.update(kicker="ลงมือทำ · พิมพ์คำสั่งเองทีละขั้น", group="ลำดับของ LAB")
    add(E.tbl("บทนี้มี 5 LAB ทำตามลำดับ แต่ละ LAB มีผลที่ต้องได้ก่อนไปต่อ", T(
        ["LAB", "ทำอะไร", "ผลที่ต้องได้"],
        [["**LAB 1**", "ติดตั้ง Docker Desktop", "Docker Desktop ขึ้น **Engine running**"],
         ["**LAB 2**", "เตรียม VS Code", "VS Code มีแถบ **Containers**"],
         ["**LAB 3**", "สร้าง container `devtools`", "Docker Desktop แสดง `devtools` มีจุดสีเขียว"],
         ["**LAB 4**", "เข้าไปทำงานใน container", "เข้าได้ทั้ง VS Code, JupyterLab และ SSH"],
         ["**LAB 5**", "ตรวจเครื่องมือ และใช้ MLflow", "MLflow แสดง run ชื่อ `first-run` ที่เราบันทึกเอง"]]), tag=""))

    # ============================================================ LAB 1
    CTX.update(kicker="LAB 1 · ติดตั้ง Docker Desktop", group="LAB 1 · Docker Desktop")
    add(explain("ดาวน์โหลด Docker Desktop แล้วติดตั้งแบบ WSL 2", A + "00-docker-download-menu.png", [
        "เปิด **docker.com/products/docker-desktop** แล้วกด **Download Docker Desktop**",
        "Intel / AMD เลือก **Windows – AMD64** · Windows on Arm เลือก **ARM64** · Mac เลือกตามชิป",
        "เปิด `Docker Desktop Installer.exe` ใช้ค่าเริ่มต้น เลือก **Use WSL 2 instead of Hyper-V**",
        "กด Close แล้วรีสตาร์ตถ้าระบบขอ"]))
    add(explain("เปิดโปรแกรม แล้วรอจนมุมล่างซ้ายขึ้น Engine running", A + "01-docker-desktop-open-check.gif", [
        "ดับเบิลคลิกไอคอน **Docker Desktop** หรือค้นหาจาก Start menu",
        "รอหน้าต่างโปรแกรมเปิด ครั้งแรกใช้เวลาสักครู่",
        "มุมล่างซ้ายต้องขึ้น **Engine running**",
        "เพิ่งติดตั้ง หน้า **Containers** จะว่าง ซึ่งเป็นเรื่องปกติ"]))
    add(explain("ค้นหา PowerShell จากช่อง Search แล้วตรวจ Docker ด้วย 2 คำสั่ง", A + "01-powershell-docker-check.gif", [
        "คลิกช่อง **Search** พิมพ์ `PowerShell` แล้วกด Enter",
        "`docker --version` ได้เลขเวอร์ชันของ Docker",
        "`docker info` ส่วนท้ายมี **Operating System: Docker Desktop**, CPUs และ Total Memory",
        "ถ้าขึ้น *error during connect* ให้รอ **Engine running** แล้วลองใหม่"]))

    # ============================================================ LAB 2
    CTX.update(kicker="LAB 2 · เตรียม VS Code", group="LAB 2 · VS Code")
    add(explain("ติดตั้งส่วนขยาย Dev Containers และ Container Tools", A + "02-vscode-dev-containers-install.gif", [
        "คลิก **Extensions** หรือกด `Ctrl+Shift+X`",
        "ค้นหา **Dev Containers** ของ Microsoft แล้วกด **Install**",
        "ค้นหา **Container Tools** ของ Microsoft แล้วกด **Install**",
        "คลิก **ไอคอนรูปกล่อง** ที่แถบซ้าย"]))
    add(explain("แถบ Containers ขึ้นมา แปลว่า VS Code มองเห็น Docker แล้ว", A + "02-container-tools-panel.png", [
        "กรอบแดงเล็กคือ **ไอคอนรูปกล่อง** ที่แถบซ้าย",
        "กรอบแดงใหญ่คือแถบ **Containers**, **Images**, **Registries**, **Networks**",
        "หัวข้อ Containers ยังว่าง เพราะยังไม่ได้สร้าง container"]))

    # ============================================================ LAB 3
    CTX.update(kicker="LAB 3 · สร้าง container devtools ด้วยคำสั่ง Docker", group="LAB 3 · สร้าง container")
    add(explain("LAB 3.1 · ดึง image ด้วย docker pull แล้วตรวจด้วย docker images", A + "03-docker-pull.gif", [
        "เปิด PowerShell แล้วพิมพ์ `docker pull tuchsanai/devtools:2569_2`",
        "รอจนขึ้น **Status: Downloaded newer image** ครั้งแรกใช้เวลาหลายนาที",
        "พิมพ์ `docker images tuchsanai/devtools`",
        "เห็นแถว `tuchsanai/devtools:2569_2` แปลว่า image อยู่ในเครื่องแล้ว"]))
    add(S("LAB 3.2 · คำสั่ง docker run บรรทัดเดียว Docker ตอบกลับเป็นรหัสของ container",
          cmd("docker run -dit --name devtools --hostname devtools --privileged -p 2222:22 -p 8885:8888 -p 5001:5000 tuchsanai/devtools:2569_2")
          + shot(A + "03-docker-run.gif", "ภาพเคลื่อนไหว docker run ใน PowerShell")
          + cap("`--name devtools` คือชื่อ container · `--privileged` ให้รัน Docker ซ้อนข้างในได้ · `-p <เครื่องเรา>:<container>` เปิด port ออกมาที่เครื่องของเรา"), maxfs=1.15))
    add(E.tbl("เปิด port เท่าที่จำเป็น 3 ตัว: SSH, JupyterLab และ MLflow", T(
        ["บริการ", "port บนเครื่องเรา", "port ใน container", "ใช้เมื่อ"],
        [["SSH", "**2222**", "22", "LAB 4.3"],
         ["JupyterLab", "**8885**", "8888", "LAB 4.2"],
         ["MLflow UI", "**5001**", "5000", "LAB 5.2"]]),
        post=note("port 5000 บน macOS ถูก AirPlay Receiver ใช้อยู่ วิชานี้จึงเปิด MLflow ออกมาที่ `5001` เหมือนกันทุกเครื่อง ส่วนใน container ยังเป็น `5000`", label="ทำไม MLflow ใช้ 5001")
        + note("ลบด้วย `docker rm -f devtools` แล้วรันใหม่โดยเปลี่ยนเลข **ฝั่งซ้าย** เช่น `-p 2223:22` เลขฝั่งขวาห้ามเปลี่ยน", label="ถ้า port ชน"), tag=""))
    add(explain("LAB 3.3 · ใน Docker Desktop แถว devtools ต้องมีจุดสีเขียว", A + "03-docker-desktop-check.gif", [
        "เปิด **Docker Desktop** แล้วคลิก **Containers**",
        "แถว **devtools** มีจุดสีเขียว แปลว่ากำลังรัน",
        "คอลัมน์ Image เป็น `tuchsanai/devtools:2569_2` และ Port(s) มี **Show all ports (3)**",
        "มุมล่างซ้ายขึ้น **Engine running**"]))

    # ============================================================ LAB 4
    CTX.update(kicker="LAB 4 · เข้าไปทำงานใน container", group="LAB 4 · เข้า container")
    add(E.tbl("3 ทางเข้า ไปที่เครื่องเดียวกันและเห็นไฟล์ชุดเดียวกัน", T(
        ["ทางเข้า", "เปิดอย่างไร", "เหมาะกับ"],
        [["**VS Code** (Attach)", "คลิกขวาที่ `devtools` ในแถบ Containers", "เขียนโค้ดหลายไฟล์ ทางหลักของวิชา"],
         ["**JupyterLab**", "เบราว์เซอร์ที่ `localhost:8885/lab`", "ทดลองโค้ดทีละ cell และใช้ Terminal"],
         ["**SSH**", "`ssh root@localhost -p 2222`", "ฝึกเข้าเครื่องจากระยะไกลแบบ server จริง"]]), tag=""))
    add(explain("LAB 4.1 · คลิกขวาที่ devtools แล้วเลือก Attach Visual Studio Code", A + "04-vscode-attach.gif", [
        "เปิด **VS Code** คลิก **ไอคอนรูปกล่อง**",
        "หาแถว `tuchsanai/devtools:2569_2 devtools`",
        "**คลิกขวา** แล้วเลือก **Attach Visual Studio Code**",
        "ครั้งแรกรอหลายนาทีเพื่อติดตั้ง VS Code Server ครั้งถัดไปใช้ไม่กี่วินาที"]))
    add(explain("มุมล่างซ้ายระบุ Container และ Terminal ขึ้น root@devtools", A + "04-vscode-attached.png", [
        "แถบล่างซ้าย: **Container tuchsanai/devtools:2569_2 (devtools)**",
        "Terminal: prompt `root@devtools:/workspace#`",
        "Explorer: ไฟล์ใน `/workspace` ของ container"]))
    add(explain("LAB 4.2 · เปิดเบราว์เซอร์ที่ localhost:8885/lab เข้า JupyterLab ได้ทันที", A + "04-jupyterlab-open.gif", [
        "เปิด **Google Chrome**",
        "พิมพ์ `localhost:8885/lab` แล้วกด Enter ไม่ต้องใส่รหัสผ่าน",
        "คลิก **Terminal** ในกลุ่ม Other หรือ **Python 3** เพื่อสร้าง notebook",
        "prompt ขึ้นต้นด้วย `root@devtools` แปลว่าอยู่ใน container"]))
    add(explain("LAB 4.3 · SSH เข้า devtools ด้วยวิธีเดียวกับที่ใช้เข้า server จริง", A + "04-ssh-login-check.gif", [
        "เปิด **PowerShell** พิมพ์ `ssh root@localhost -p 2222`",
        "ครั้งแรกพิมพ์ `yes`",
        "ใส่รหัสผ่าน `passwd` ขณะพิมพ์ไม่มีตัวอักษรขึ้นบนจอ",
        "prompt เปลี่ยนเป็น `root@devtools` แปลว่าเข้าได้แล้ว"],
        post=note("ภาพนี้จำลองการพิมพ์ ข้อความคัดจากผลจริงของ container", label="หมายเหตุ")))

    # ============================================================ LAB 5
    CTX.update(kicker="LAB 5 · ตรวจเครื่องมือ และใช้ MLflow", group="LAB 5 · MLflow")
    add(explain("LAB 5.1 · คลิก Terminal ใน JupyterLab แล้วตรวจเครื่องมือ 5 ตัว", A + "05-tools-check.gif", [
        "เปิด JupyterLab แล้วคลิก **Terminal**",
        "พิมพ์ `python --version`, `node -v`, `git --version`, `docker --version`",
        "พิมพ์ `mlflow --version` ต้องได้ `mlflow, version 3.18.0`",
        "ทุกคนต้องได้คำตอบตรงกัน เพราะใช้ image เดียวกัน"]))
    add(explain("LAB 5.2 · สั่งเปิด MLflow server จาก Terminal ของ JupyterLab", A + "05-mlflow-server-start.gif", [
        "`mkdir -p /workspace/mlflow-server` แล้ว `cd /workspace/mlflow-server`",
        "`mlflow server --host 0.0.0.0 --port 5000`",
        "รอบรรทัด **Uvicorn running on http://0.0.0.0:5000**",
        "ปล่อยแท็บ Terminal นี้ไว้ ห้ามปิด"]))
    add(explain("เปิด Google Chrome ที่ localhost:5001 แล้วหน้า MLflow ขึ้นมา", A + "05-mlflow-open.gif", [
        "เปิด **Google Chrome** พิมพ์ `localhost:5001` แล้วกด Enter",
        "หน้า **Welcome to MLflow** ขึ้นมา แปลว่าต่อถึง server ใน container แล้ว",
        "คลิก **Model training** ที่มุมซ้ายบน",
        "เครื่องเราใช้ port **5001** ส่วนใน container เป็น port **5000**"]))
    add(explain("LAB 5.3 · เขียนโค้ดและรันใน JupyterLab แล้วเปิด MLflow อีกแท็บเพื่อดูผล", A + "05-mlflow-jupyter-pipeline.gif", [
        "เข้าโฟลเดอร์ **workspace** สร้างโฟลเดอร์ `week01`",
        "สร้าง **Python File** เปลี่ยนชื่อเป็น `hello_mlflow.py`",
        "พิมพ์โค้ด กด `Ctrl+S` แล้วรัน `python hello_mlflow.py` ใน Terminal",
        "เปิดแท็บใหม่ `localhost:5001` ดู run **first-run**"]))
    code_py = ('import mlflow\n\nmlflow.set_tracking_uri("http://localhost:5000")\nmlflow.set_experiment("week01-hello")\n\n'
               'with mlflow.start_run(run_name="first-run"):\n    mlflow.log_param("learning_rate", 0.01)\n    mlflow.log_metric("accuracy", 0.95)\n\n'
               'print("logged to MLflow")')
    add(S("โค้ดใน hello_mlflow.py ส่ง parameter และ metric ไปที่ MLflow server",
          '<div class="cols"><div class="col">%s%s</div><div class="col">%s</div></div>' % (
              E.pre_html(code_py, "python"), cmd("cd /workspace/week01\npython hello_mlflow.py"),
              E.table_html(T(["บรรทัด", "ทำอะไร"], [
                  ["`set_tracking_uri`", "บอกว่า MLflow server อยู่ที่ไหน โค้ดรันใน container จึงใช้ port `5000`"],
                  ["`set_experiment`", "ตั้งชื่อกลุ่มของการทดลอง"],
                  ["`start_run`", "เปิดการทดลองหนึ่งครั้ง"],
                  ["`log_param`, `log_metric`", "บันทึกค่าที่ตั้งไว้ และค่าที่วัดได้"]])))
          + note("ห้ามตั้งชื่อไฟล์หรือโฟลเดอร์ของตัวเองว่า `mlflow` เพราะ Python จะ import สิ่งนั้นแทนไลบรารีจริง", label="ข้อควรระวัง"), maxfs=1.2))
    add(explain("run ชื่อ first-run แสดง accuracy 0.95 และ learning_rate 0.01", A + "05-mlflow-first-run.png", [
        "**Model training** → experiment **week01-hello** → run **first-run**",
        "Metrics: `accuracy` = 0.95",
        "Parameters: `learning_rate` = 0.01",
        "ตัวเลขนี้พิมพ์ใส่เองเพื่อทดสอบ ใน LAB ถัดไปจะมาจากการเทรนจริง"]))

    # ============================================================ จบ
    CTX.update(kicker="", group="จบบท")
    add(E.divider("จบ LAB", "Linux หนึ่งเครื่องที่เหมือนกันทุกคน พร้อมใช้ทั้งเทอม",
                  '<p>มี Python, Git, Docker, Node.js และ MLflow · เข้าได้ทาง VS Code, JupyterLab และ SSH</p>'
                  '<p>รายละเอียดทุกขั้นตอน: <a href="README.md" target="_blank">README.md</a></p>', A + "slides/story-3-shared.jpg"))
    return E.SL


if __name__ == "__main__":
    for st in (sys.stdout, sys.stderr):
        if hasattr(st, "reconfigure"):
            st.reconfigure(encoding="utf-8", errors="replace")
    E.write(build(), out=OUT, title=TITLE)
    if "--linked" not in sys.argv:      # ค่าเริ่มต้น = ไฟล์เดียวจบ · ใส่ --linked เพื่ออ้างภาพจาก assets/ (ไฟล์เล็ก ใช้ตอนตรวจ)
        embed_assets(os.path.join(E.ROOT, OUT))
