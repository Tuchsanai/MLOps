#!/usr/bin/env python3
"""สร้าง slide.html ของ Week 01 จาก README.md และภาพในโฟลเดอร์ images/

  python tools/build_slides.py     (รันจากโฟลเดอร์ week01)

เนื้อหาเดินเป็นเรื่องเดียวต่อเนื่อง ไม่แบ่งภาค · 1 หน้า 1 ประเด็น · ข้อความข้างภาพไม่ซ้ำป้ายในภาพ
ข้อเท็จจริง ปี และตารางอ่านจาก README.md ตอนสร้าง · โครงเรื่องฉบับแรกเขียนโดย cyolo1 (Codex)
แล้วจัดหน้าใหม่ตามผลวิเคราะห์รายหน้าของ gyolo1 (Gemini)
ภาพเสมือนจริงใช้ 7 หน้า (ปก คำถามเปิดคาบ หน้าคั่น 2 หน้า กรณีจริง 2 เรื่อง หน้าจบ) ราว 15% ของทั้งชุด
"""

import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
import slides_engine as E
from slides_engine import CTX, add, explain, fig, md, note, para, sec, table, tbl, tiles

OUT = "slide.html"
TITLE = "Week 01 · MLOps"
S = E.slide

E.CSS += """
/* ภาพซ้ายกับขั้นตอนขวาแบ่งพื้นที่ใกล้เคียงกัน และข้อความไทยไม่ทิ้งคำเดียวไว้ท้ายบรรทัด */
.ex{gap:44px}
.ex .fig{flex:1.2 1 0}
.stp span:last-child,.cap,.note,td,th,.tile .s{text-wrap:pretty}
h2,.bigq,.cover h1,.divider h1{text-wrap:balance}
/* หน้าประโยคใหญ่: อยู่กลางหน้าทั้งแนวตั้งและแนวนอน */
.slide.discussion .body{justify-content:center;align-items:center;text-align:center;gap:30px}
.discussion .bigq{margin:0!important;max-width:1280px}
.discussion .situation{max-width:1180px;font-size:1.15em;line-height:1.5;color:var(--muted);margin:0}
.discussion .tiles{width:100%;max-width:1180px;text-align:left}
.goals ol{padding-left:1.7em}
.goals li{padding-left:.35em;margin:.7em 0}
.goals li::marker{color:var(--teal);font-weight:700}
.twoq ol{font-size:1.7em;font-weight:700;color:var(--navy);line-height:1.4}
.twoq li{margin:.9em 0}
.slide.read-table .body{justify-content:center}
.slide.read-table table{table-layout:fixed}
.slide.read-table th:first-child{width:21%}
.slide.read-table td{line-height:1.5;padding-top:.6em;padding-bottom:.6em}
.levels .stp .n{display:none}
.wide .ex .fig{flex:1.75 1 0}
.cover .inner,.divider.photo .inner{justify-content:center}
.cover .inner .small{font-size:30px;font-weight:700;letter-spacing:.06em;color:#7fe3e0}
.cover .inner h1{font-size:76px;line-height:1.08;margin-top:14px;max-width:820px}
.cover .inner .sub{font-size:32px;line-height:1.4;color:#e8f0ff;margin-top:26px;max-width:800px}
.cover .inner .who{font-size:23px;line-height:1.5;color:#cfe0ff;margin-top:44px;padding-top:20px;border-top:2px solid rgba(255,255,255,.28);max-width:760px}
.cover .inner .who b{color:#fff;font-size:1.12em}
.divider .inner .big{font-size:58px;line-height:1.15;margin:8px 0 18px;text-wrap:balance}
.cover .inner .imgnote,.divider .inner .imgnote{right:auto;left:96px;bottom:50px}
.divider .inner a{color:#bfe9ff}
"""


def paragraph(section, prefix):
    return " ".join(para(section, prefix)["lines"])


def picture(section, index=0):
    """ภาพของหัวข้อนั้นใน README"""
    return [b["src"] for b in sec(section) if b["t"] == "img"][index]


def topic(number):
    """ตั้งชื่อเรื่องที่มุมบนของหน้า จากตารางสารบัญของ README · คืนคำถามของเรื่องนั้น"""
    _, link, question = table("สารบัญ", "หัวข้อ")["rows"][number - 1]
    name = E.plain(link)
    CTX.update(kicker=name, group=name)
    return name, question


def turn(number, title, img):
    """หน้าคั่นภาพถ่ายเต็มหน้า ใช้เฉพาะจุดที่เรื่องเปลี่ยนจาก MLOps แบบดั้งเดิมไปสู่ของใหม่"""
    name, question = topic(number)
    add(E.divider(name, title, f"<p>{md(question)}</p>", img=f"images/{img}.jpg"))


def years(section, prefix):
    return re.findall(r"[0-9]{4}", paragraph(section, prefix))


def big(title, sentence, lead="", extra=""):
    """ประโยคใหญ่กลางหน้า"""
    html = (f'<p class="situation">{md(lead)}</p>' if lead else "") + f'<p class="bigq">{md(sentence)}</p>'
    add(S(title, html + extra, cls="discussion"))


def reading_table(title, t, post="", tag=""):
    slide = tbl(title, t, post=post, tag=tag)
    slide["cls"] = "read-table"
    add(slide)


def opening():
    CTX.update(kicker="", group="เปิดคาบ")
    course = E.plain(paragraph("Week 01", "**Machine Learning Operations").split(" · ")[0])
    teacher = paragraph("Week 01", "ผู้สอน").split(": ", 1)[1]
    place = paragraph("Week 01", "คณะเทคโนโลยีสารสนเทศ")
    cover = {"raw": '<div class="shade"></div><div class="inner">'
                    '<div class="small">Week 01</div>'
                    f'<h1>{E.esc(course)}</h1>'
                    '<div class="sub">ภาพรวมของ MLOps<br>จากวงจรแบบดั้งเดิม สู่ยุค LLM และ AI Agent</div>'
                    f'<div class="who"><b>{E.esc(teacher)}</b><br>{E.esc(place)}</div>'
                    '<div class="imgnote">ภาพจำลอง</div></div>',
             "cls": "cover", "style": ' style="background-image:url(images/p00_cover.jpg)"',
             "title": course, "kicker": "", "tag": "", "lead": ""}
    add(cover)

    add(E.hero("คำถามเปิดคาบ · ตัวเลขสมมติ", "เทรนโมเดลเสร็จแล้ว พรุ่งนี้เปิดให้ลูกค้าใช้ได้เลยหรือไม่",
               "images/p01_part1.jpg", [
                   ("accuracy ใน Jupyter Notebook", "95%", "เทรนโมเดลเสร็จแล้วบนเครื่องของเราเอง", ""),
                   ("ลูกค้าต่อวัน", "10,000", "หัวหน้าสั่งให้เปิดใช้จริงพรุ่งนี้", ""),
               ], post=note("จากไฟล์ .ipynb ไฟล์นั้น ต้องทำอะไรต่อ และอะไรจะพังเป็นอย่างแรก", label="คำถาม")))


def notebook_to_system():
    topic(1)
    add(explain("เมื่อเปิดให้ลูกค้าใช้ เงื่อนไขของการทำนายเปลี่ยนไปทุกข้อ", picture("1.1"), [
        "ข้อมูลไม่ใช่ไฟล์นิ่ง แต่ **ไหลเข้ามาใหม่ทุกวัน** และเปลี่ยนรูปแบบได้",
        "**prediction (คำทำนาย)** ที่ผิดกระทบลูกค้าทันที แก้แล้วรันใหม่ไม่ได้",
        "ทีมมักไม่มี **label (เฉลย)** ทันที จึงไม่รู้ว่าวันนี้โมเดลผิดไปกี่ครั้ง",
    ]))
    add(fig("โค้ดของโมเดลเป็นกล่องเล็กกล่องเดียว งานส่วนใหญ่อยู่รอบโมเดล", picture("1.2"),
            "จากเปเปอร์ Hidden Technical Debt in Machine Learning Systems ของทีมวิจัย Google ปี **2015**"))
    CTX["kicker"] = "นิยาม"
    big("MLOps ทำให้โมเดลถูกสร้างซ้ำ นำขึ้นให้บริการ และดูแลต่อได้",
        "**MLOps** คือการนำวิธีทำงานของวิศวกรรมซอฟต์แวร์ การจัดการข้อมูล และการดูแลระบบ มาใช้กับโมเดล",
        lead="Machine Learning Operations")


def whole_project():
    topic(2)
    CTX["kicker"] = "จาก DevOps สู่ MLOps"
    add(explain("DevOps ดูแลโค้ด ส่วน MLOps ต้องดูแลโค้ด ข้อมูล และโมเดล", picture("2.2"), [
        "**DevOps** (ปี 2009) ใช้ Version Control เก็บประวัติของโค้ด และใช้ **CI/CD (Continuous Integration / Continuous Delivery)** ทดสอบแล้วปล่อยซอฟต์แวร์อัตโนมัติ",
        "ระบบ ML เรียนรู้กฎจากข้อมูล จึง **แย่ลงได้ทั้งที่ไม่มีใครแก้โค้ด**",
        "**MLOps** ขยายแนวปฏิบัติเดิมให้ครอบคลุมข้อมูลและโมเดล",
    ]))
    CTX["kicker"] = "ภาพรวมที่ 1 · เส้นทางของงาน"
    add(fig("โครงการ ML มีแปดขั้น ตั้งแต่ Requirement ถึง Monitoring", picture("2.3"),
            "ตัวอย่างตลอดบทคือร้านค้าออนไลน์ที่ใช้ **Classifier (โมเดลจัดหมวด)** คัดแยกคำร้องของลูกค้า · ขั้นที่ 1 กำหนด metric (ตัวชี้วัด) ที่ทุกขั้นต้องผ่าน"))
    CTX["kicker"] = "ภาพรวมที่ 2 · วงจร"
    add(fig("MLOps Lifecycle จัดแปดขั้นเป็นสาม pipeline ที่ต่อกันเป็นวงจร", picture("2.4"),
            "ขั้นที่ 2 ถึง 5 คือ **Build Pipeline** · ขั้นที่ 6 และ 7 คือ **Deploy Pipeline** · ขั้นที่ 8 คือ **Monitoring Pipeline** · ขั้นที่ 1 กำหนดเกณฑ์ให้ทั้งสาม"))
    CTX["kicker"] = "ภาพรวมที่ 3 · เครื่องมือ"
    add(fig("แต่ละ pipeline มีเครื่องมือตัวแทน ยังไม่ต้องใช้เป็น แต่ต้องรู้ว่าอยู่ตรงไหน", picture("2.5"),
            "วิชานี้จะได้ลงมือกับ **Git, DVC, MLflow, Docker และ REST API** ส่วนที่เหลือให้รู้จักหน้าที่ไว้"))
    reading_table("เครื่องมือแต่ละตัวมีหน้าที่เดียวที่ชัดเจน", table("2.5", "Pipeline"))
    CTX["kicker"] = "ภาพรวมที่ 4 · ระบบหลัง deploy"
    add(fig("เมื่อ deploy (นำขึ้นให้บริการ) แล้ว โมเดลเป็นบริการหนึ่งตัวในระบบใหญ่", picture("2.6"),
            "**แถวบน** คือเส้นทางของคำขอจากลูกค้า ผ่านคิวไปยัง Model API ที่รันด้วย Docker Compose หรือ Kubernetes · **แถวล่าง** คือเส้นทางของโค้ดและโมเดลก่อนขึ้นให้บริการ"))
    CTX["kicker"] = "Message Broker"
    add(explain("Message Broker รับคำขอเข้าคิว ระบบจึงไม่ล่มเมื่อคำขอเข้ามาพร้อมกัน", picture("2.6", 1), [
        "**Message Broker** เช่น RabbitMQ หรือ Kafka คือคิวกลางที่รับคำขอไว้ก่อน",
        "**Worker** คือ Model API แต่ละตัว หยิบงานจากคิวไปทำทีละงาน",
        "ช่วง 11.11 คำขอทุกชิ้นรอในคิวจนถึงรอบ และทีม **เพิ่ม Worker** ได้เมื่อคิวยาว",
    ]))
    CTX["kicker"] = "Docker กับ Docker Compose หรือ Kubernetes"
    add(explain("Docker แพ็กบริการทีละตัว แล้วใช้ Docker Compose หรือ Kubernetes รันทั้งระบบ", picture("2.7"), [
        "**Docker** แพ็กโมเดลและสิ่งที่ต้องใช้รันเป็น container หนึ่งก้อน รันที่ไหนก็ได้ผลเดิม",
        "**Docker Compose** เขียนรายการ container ของทั้งระบบไว้ในไฟล์เดียว แล้วสั่งรันพร้อมกัน",
        "**Kubernetes** ทำหน้าที่เดียวกันบนเครื่องจำนวนมาก เพิ่มหรือลด container ตามภาระ ใช้กับระบบขนาดใหญ่",
    ]))


def build_and_deploy():
    topic(3)
    slide = explain("Build Pipeline มีสี่ขั้น แต่ละขั้นกันปัญหาคนละอย่าง", picture("3.1"), [
        "**Data Ingestion** ตรวจข้อมูลก่อนใช้ (data validation) กันข้อมูลเสียเข้าโมเดล",
        "**Model Training** รันซ้ำได้ และบันทึกทุกการทดลอง (experiment tracking)",
        "**Model Testing** วัดบน test set และวัดแยกกลุ่ม เพราะ accuracy รวมซ่อนกลุ่มเล็กที่สำคัญได้",
        "**Model Packaging and Registering** เก็บทุกรุ่นใน Model Registry จึง rollback (ย้อนกลับ) ได้",
    ])
    slide["cls"] = "wide"
    add(slide)
    started, reported = years("3.1", "**กรณีจริง")
    add(E.hero("กรณีจริง · ขั้น Model Testing ที่ขาดไป", "เครื่องมือคัดใบสมัครของ Amazon หักคะแนนผู้สมัครหญิง",
               "images/h_amazon.jpg", [
                   ("เริ่มพัฒนา", started, "training data คือใบสมัครย้อนหลังราว 10 ปี ซึ่งส่วนใหญ่มาจากผู้ชาย", ""),
                   ("Reuters รายงานว่ายุติโครงการ", reported, "โมเดลหักคะแนนใบสมัครที่มีคำว่า women's", ""),
               ], post=note("training data มี bias (อคติ) ของอดีตติดมา ต้องวัดแยกกลุ่มจึงจะเห็น", label="บทเรียน")))
    add(explain("Deploy Pipeline ทดสอบทั้งบริการ ไม่ใช่เฉพาะโมเดล", picture("3.2"), [
        "**Model Testing** อยู่ใน Build Pipeline ถามว่า prediction ถูกหรือไม่",
        "**Application Testing** อยู่ใน Deploy Pipeline ถามเรื่อง latency (เวลาตอบ) load (ปริมาณคำขอ) และ fallback (แผนสำรองเมื่อโมเดลล่ม)",
        "เมื่อผ่านแล้ว ทีมเปิดให้ผู้ใช้กลุ่มเล็กก่อน และเก็บรุ่นเดิมไว้ rollback",
    ]))
    slide = explain("องค์กรเพิ่ม automation ทีละ Level ไม่มีใครเริ่มที่ Level 2", picture("3.3"), [
        "**Level 0** ทุกขั้นทำด้วยมือ (manual)",
        "**Level 1** มีข้อมูลใหม่ ระบบ train และ deploy โมเดลเอง เรียกว่า Continuous Training",
        "**Level 2** แก้โค้ดของ pipeline แล้ว CI/CD ทดสอบและ deploy ให้เอง",
    ])
    slide["cls"] = "levels"
    add(slide)


def monitoring():
    topic(4)
    add(explain("โมเดลแย่ลงได้ทั้งที่ไม่มีใครแตะ จึงต้องมี Monitoring Pipeline", picture("4.3"), [
        "**Monitoring** ไม่มี label ทันที ทีมจึงเฝ้าดูว่า input data และ prediction ยังเหมือนตอน training หรือไม่",
        "**Analysis** หา root cause (สาเหตุ) ก่อน แล้วเลือก Fix data pipeline, Retrain หรือ Rollback",
        "**Governance** กำหนดว่าใครอนุมัติ และมี audit trail (บันทึกตรวจย้อนหลัง) ว่ารุ่นไหนตัดสินเรื่องใด",
    ]))
    add(explain("สิ่งที่ทำให้โมเดลแย่ลงมีสองแบบ", picture("4.1"), [
        "**Data Drift** คือ input data ไม่เหมือน training data เช่น คำร้องเรื่องโค้ดส่วนลดช่วง 11.11",
        "**Concept Drift** คือข้อความแบบเดิมมีความหมายใหม่ เช่น มิจฉาชีพเปลี่ยนวิธีหลอก",
        "ผลของทั้งสองแบบคือโมเดลทำนายแย่ลง เรียกรวมว่า **Model Drift**",
    ]))
    year = years("4.3", "**กรณีจริง")[0]
    add(E.hero("กรณีจริง · เมื่อโลกเปลี่ยนเร็วกว่าโมเดล", "Zillow Offers ซื้อบ้านแพงกว่าที่ขายได้จริง",
               "images/h_zillow.jpg", [
                   ("ปิดธุรกิจในเดือนพฤศจิกายน", year, "ตลาดผันผวน โมเดลทำนายราคาสูงเกินจริง ขาดทุนหลายร้อยล้านดอลลาร์", ""),
               ], post=note("เมื่อ prediction ผูกกับเงินจริง ต้องมี Monitoring และคนที่หยุดระบบได้", label="บทเรียน")))


def llm_and_agents():
    turn(5, "ของที่ต้องดูแลเปลี่ยนไป แต่คำถามยังเป็นคำถามเดิม", "p05_part5")
    add(fig("งานดูแลระบบผ่านมาห้ายุค จาก DevOps ถึง AgentOps", picture("5.1"),
            "ปีในภาพคือปีเริ่มต้นโดยประมาณ · **LLM** คือ Large Language Model · ปี 2024 **MCP (Model Context Protocol)** เป็นมาตรฐานเชื่อม LLM กับ tool"))
    add(explain("ระบบคัดแยกคำร้องเปลี่ยนรูปไปสามแบบตามยุค", picture("5.2"), [
        "**Classifier** ให้หมวดของคำร้อง ผิดแล้วเรื่องไปผิดทีม",
        "**LLM + RAG (Retrieval-Augmented Generation)** ค้นเอกสารนโยบายก่อนแล้วร่างคำตอบ ผิดแล้วลูกค้าได้ข้อมูลผิด",
        "**AI Agent** ตรวจพัสดุและคืนเงินเอง ผิดแล้วเงินออกจากระบบจริง",
    ]))
    incident, ruling = years("5.2", "**กรณีจริง: ตอบผิด")
    year, = years("5.2", "**กรณีจริง: ทำผิด")
    CTX["kicker"] = "กรณีจริงสองเรื่อง"
    add(explain("กรณีจริง: ตอบผิดที่ Air Canada และทำผิดที่ Replit", "images/13_risk_ladder.jpg", [
        f"**ตอบผิด** ปี {incident} แชตบอตของ Air Canada แจ้งนโยบายส่วนลดผิด ปี {ruling} สายการบินถูกตัดสินให้ชดใช้ (เกิดก่อนยุค LLM แต่บทเรียนใช้ได้เหมือนกัน)",
        f"**ทำผิด** ปี {year} Replit AI Agent ลบฐานข้อมูลจริง ทั้งที่ถูกสั่งห้ามแก้ไข",
        "ยิ่งระบบทำงานเองได้มาก ยิ่งต้องมี **guardrail (ด่านป้องกัน)** คือ permission (สิทธิ์) ที่จำกัด และ human approval (คนอนุมัติ)",
    ]))
    CTX["kicker"] = "LLMOps กับ AgentOps"
    add(S("แยก LLMOps กับ AgentOps ด้วยคำถามเดียว",
          '<p class="bigq">ระบบนี้เรียก tool แล้วลงมือทำหลายขั้นเองหรือไม่</p>'
          + tiles([("LLMOps", "ไม่", "ระบบให้คำตอบเป็นข้อความ หนึ่งคำถามได้หนึ่งคำตอบ", ""),
                   ("AgentOps", "ใช่", "ระบบวางแผน เรียก tool หลายขั้น และเปลี่ยนข้อมูลหรือเงินในระบบจริงได้", "")]),
          cls="discussion"))
    add(fig("คำร้องเดียวกัน: ระบบ LLM จบที่ข้อความ ส่วน AI Agent จบที่เงินออกจากระบบ", picture("5.5"),
            "**LLMOps** ดูแล 1 request ได้ 1 response · **AgentOps** ดูแล 1 task ที่มีหลาย step และต้องมี Human approval ก่อนขั้นที่ย้อนกลับไม่ได้"))
    reading_table("งาน Operations ต่างกันห้าเรื่อง", table("5.5", ""),
                  post=note("AgentOps เท่ากับ LLMOps ทั้งหมด บวกการควบคุมการกระทำ", label="สรุป"))
    topic(5)
    reading_table("สาม pipeline ยังตอบคำถามเดิม เมื่อเปลี่ยนเป็น LLM และ AI Agent", table("5.3", "คำถามเดิม"))
    add(fig("หลักห้าข้อของงานดูแลระบบใช้ได้ทุกยุค", picture("5.4"),
            "วิชานี้จึงสอน MLOps แบบดั้งเดิมเป็นฐาน แล้วต่อยอดไป LLM และ AI Agent"))


def year_2027():
    turn(6, "ปี 2026 AI Agent เดินวงจร MLOps ได้เอง", "p07_part6")
    CTX["kicker"] = "สิ่งที่เกิดขึ้นแล้วในปี 2026"
    big("AI Agent ไม่ใช่ของใหม่แล้ว ของใหม่คือทำงานต่อเนื่องเองได้นาน",
        "Agent เขียนโปรแกรม เช่น **Claude Code** และ **Codex** รับเป้าหมายแล้วเขียน รัน ตรวจ และแก้ซ้ำจนผ่านเกณฑ์ได้เอง",
        lead="AI Agent ถูกใช้งานจริงมาตั้งแต่ปี 2025")
    add(fig("Agent เดินวงจรได้ทั้งรอบ คนกำหนดเป้าหมาย อนุมัติ และรับผิดชอบ", picture("6.2"),
            "งานความเสี่ยงต่ำปล่อยให้วงจรเดินเอง งานความเสี่ยงสูงต้องผ่าน **Human approval** และองค์กรยังเป็นผู้รับผิดชอบต่อผล"))
    CTX["kicker"] = "Pipeline ทั้งเส้นเมื่อ AI Agent เป็นผู้เดิน · องค์ประกอบแต่ละอย่างอธิบายในหน้าถัดไป"
    add(fig("Pipeline ทั้งเส้น: Agent เดินทุกขั้น คนอยู่ที่ต้นทางและด่านอนุมัติ", picture("6.2", 1),
            "ภาพนี้ย่อเส้นทาง 8 ขั้นเหลือ 6 ขั้นหลัก งานยังเป็นงานเดิม สิ่งที่เปลี่ยนคือ **ใครเป็นผู้เดิน** และ **ฐานที่ทีมต้องเตรียมให้**"))
    CTX["kicker"] = "MCP และ Skill"
    add(explain("Agent ใช้ stack ชุดเดิม ผ่าน MCP และ Skill", picture("6.2", 2), [
        "**MCP (Model Context Protocol)** ทำให้ Agent เรียก Git, MLflow, Docker และระบบ Monitoring ได้ด้วยวิธีเดียวกัน",
        "**Skill** คือขั้นตอนของทีมที่เขียนเก็บไว้ เช่น วิธี train วิธี evaluate และวิธี deploy",
        "ทุกการกระทำถูกบันทึกเป็น **Trace** และคนยังกำหนดเป้าหมายกับอนุมัติ",
    ]))
    CTX["kicker"] = "เทคโนโลยีสำหรับปี 2027 · ส่วนที่ว่าจะเป็นงานประจำเป็นการคาดการณ์ของผู้สอน"
    add(fig("เทคโนโลยีหกอย่างนี้มีใช้แล้ว และคาดว่าจะเป็นงานประจำในปี 2027", picture("6.3"),
            "ทุกอย่างต่อยอดจากหลักของ MLOps แบบดั้งเดิม"))
    reading_table("เทคโนโลยีใหม่ทุกอย่างมีคู่เทียบใน MLOps แบบดั้งเดิม", table("6.3", "เทคโนโลยี"))
    CTX["kicker"] = "Evaluation"
    add(explain("Evaluation ของระบบสามแบบวัดคนละสิ่ง", picture("6.4", 1), [
        "**Classic ML** วัดว่า prediction ถูกหรือไม่ ด้วย test set และ metric",
        "**LLM** วัดว่าคำตอบดีหรือไม่ ด้วย evaluation set และ **LLM-as-a-judge** คือให้ LLM อีกตัวให้คะแนนตามเกณฑ์",
        "**AI Agent** วัดว่า task สำเร็จและทุก step ปลอดภัยหรือไม่ ด้วยการอ่าน Trace",
        "ทั้งสามแบบยังต้องมี **คนสุ่มตรวจ** เพราะผู้ตัดสินก็ผิดได้",
    ]))
    add(explain("Evaluation เป็นตัวตัดสินงานของ Agent", picture("6.4"), [
        "Agent ทำงานเร็วกว่าที่คนตรวจทัน สิ่งที่ยากคือ **รู้ว่างานถูกหรือไม่**",
        "ทีมจึงเขียน **evaluation set** คือโจทย์และเกณฑ์ตัดสิน ไว้ล่วงหน้า",
        "นี่คือ **Model Testing** ที่ขยายมาวัดงานทั้งชิ้น",
    ]))
    CTX["kicker"] = "Multi-agent review"
    add(explain("Multi-agent review: Agent ต่างค่ายตรวจงานของกันและกัน", picture("6.5"), [
        "Agent ตัวเดียวมัก **ผิดซ้ำที่จุดเดิม** จึงตรวจงานตัวเองได้ไม่ดี",
        "ทีมใช้ **โมเดลต่างค่าย** เพื่อให้จุดอ่อนไม่ซ้ำกัน",
        "บทเรียนนี้สร้างแบบนี้: Gemini วางโครงและตรวจข้อเท็จจริง · Codex สร้างภาพและสไลด์ · Claude เรียบเรียงและตรวจ · ผู้สอนตัดสิน",
    ]))
    CTX["kicker"] = "Skill และ Memory"
    add(explain("ของที่ทีมเขียนและดูแลเองคือสิ่งที่อยู่รอบ Agent", picture("6.6"), [
        "**Skill** คือวิธีทำงานของทีมที่เขียนเป็นไฟล์ Agent โหลดมาใช้เมื่อเจองานที่ตรง",
        "**Memory** คือบันทึกที่ Agent อ่านและเขียนข้ามรอบการทำงาน",
        "ตัวอย่างปี 2026: **pstack** ของ Lauren Tan ชุด skill ที่ทีมวิศวกรของ Cursor (เครื่องมือเขียนโค้ดด้วย AI) ใช้",
    ]))
    CTX["kicker"] = "เหตุผลที่ยังต้องเรียนพื้นฐาน"
    big("คนที่กำกับ Agent ได้ คือคนที่รู้ว่าวงจรที่ถูกต้องเป็นอย่างไร",
        "เครื่องมือเปลี่ยนทุกปี แต่วงจร การทดสอบที่ดี และสัญญาณของ drift ยังเป็นเรื่องเดิม",
        lead="ความรู้ชุดนี้คือ MLOps แบบดั้งเดิมที่วิชานี้สอน")


def course_and_closing():
    topic(7)
    add(fig("เครื่องมือและแนวคิดที่จะได้ลงมือในวิชานี้อยู่ครบทั้งสาม pipeline", picture("7. วิชานี้"),
            "บทนี้ให้แผนที่ สัปดาห์ต่อไปคือการลงมือทำทีละส่วนของวงจร"))
    reading_table("ผลลัพธ์การเรียนรู้ (CLO) ทั้งเจ็ดข้อวางลงบนวงจรได้ครบ", table("7. วิชานี้", "ส่วนของวงจร"))

    activities = para("กิจกรรมและคำถามปิดคาบ", "1.")["lines"]
    pair_time = re.search(r"จับคู่ (\d+ นาที)", activities[0])[1]
    CTX.update(kicker=f"กิจกรรมปิดคาบ · จับคู่ {pair_time}", group="กิจกรรมปิดคาบ")
    add(explain("หาด่านที่หายไป: ปัญหานี้ควรถูกจับได้ที่ pipeline ไหน", picture("1.3"), [
        "ภาพคือระบบของร้าน: Classifier อ่านคำร้อง แล้วส่งให้ทีมตามหมวด",
        "ช่วง 11.11 โมเดลจัดคำร้อง “ไม่ได้รับสินค้า” เป็น “สอบถามทั่วไป” จำนวนมาก",
        "เลือกว่าควรจับได้ที่ **Build, Deploy หรือ Monitoring Pipeline** แล้วเสนอด่านตรวจหนึ่งอย่าง",
    ]))
    CTX["kicker"] = "กิจกรรมปิดคาบ · อภิปรายทั้งห้อง"
    add(explain("ก่อนให้ AI Agent คืนเงินเอง ร้านค้าต้องมี guardrail อะไร", "images/13_risk_ladder.jpg", [
        "ร้านค้าจะเปลี่ยนจาก Classifier เป็น **AI Agent ที่คืนเงินเองได้**",
        "ระบุ **ความเสี่ยงใหม่หนึ่งข้อ** ที่ระบบเดิมไม่มี",
        "กำหนด **เงื่อนไขก่อนเปิดใช้**",
    ]))
    exit_time = re.search(r"เขียน (\d+ นาที)", activities[2])[1]
    CTX["kicker"] = f"บัตรออกจากห้อง · เขียน {exit_time}"
    add(S("ปิดคาบด้วยคำถามสองข้อ",
          '<ol><li>ขั้นใดหลังการเทรนโมเดลที่ไม่เคยนึกถึงมาก่อน</li>'
          '<li>ในสาม pipeline อยากลงมือทำส่วนใดมากที่สุด เพราะอะไร</li></ol>', cls="mid goals twoq"))

    CTX.update(kicker="จบบท · Week 01", group="จบบท")
    add(E.divider("จบ Week 01", "เครื่องมือเปลี่ยนทุกปี วงจรที่ต้องดูแลยังเป็นวงจรเดิม",
                  '<p>' + md("[อ่านบทเรียน กรณีศึกษา และแหล่งอ้างอิงใน README.md](README.md)") + '</p>',
                  img="images/p06_part6.jpg", small="Week 01 · Machine Learning Operations (MLOps)"))


def build():
    E.load("README.md")
    E.SL.clear()
    opening()
    notebook_to_system()
    whole_project()
    build_and_deploy()
    monitoring()
    llm_and_agents()
    year_2027()
    course_and_closing()
    return E.SL


if __name__ == "__main__":
    E.write(build(), out=OUT, title=TITLE)
    # เครื่องฉายในห้องเรียนใช้ฟอนต์ในเครื่องได้โดยไม่ต้องเชื่อมต่อ Google Fonts
    output_path = Path(E.ROOT, OUT)
    page = output_path.read_text(encoding="utf-8")
    page = re.sub(r'^<link [^>]*href="https://fonts\.[^>]*>\n', "", page, flags=re.MULTILINE)
    output_path.write_text(page, encoding="utf-8")
