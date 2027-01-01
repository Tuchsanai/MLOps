from parts import introduction

PART = 2
TITLE = 'ส่วนที่ 2: ปฏิบัติการ (LAB)'
QUESTION = 'นำทฤษฎีไปใช้แก้ไขสถานการณ์จริงได้อย่างไร'
ANSWER = 'ทำ LAB 1–4 ตามลำดับ โดยระบุสถานะของงานก่อนเลือกคำสั่ง ก่อนเริ่มให้เปิด container devtools ส่วน LAB 3 และ LAB 4 ต้องมีบัญชี GitHub พร้อม PAT จาก Week 02'
HINT_ABOUT = 'ส่วนนี้นำทฤษฎีจากส่วนที่ 1 มาใช้กับโครงการ `digit-lab` ใน LAB ทั้งสี่ แล้วปิดท้ายด้วยแบบฝึกและสรุปบท'
HINT_STEPS = [
    'แถบสีเขียวอมฟ้าระบุส่วนปฏิบัติการ ป้ายด้านบนของแต่ละหน้าระบุขั้นในคู่มือ LAB เพื่อให้ทำตามได้ตรงขั้น',
]
STEPS = 1
TOPICS = ['LAB 1–4 ใน devtools', 'แบบฝึกเลือกคำสั่ง', 'สรุป Git ทั้งสามสัปดาห์']


def render(step):
    return introduction(int(__name__[-2:]), PART, TITLE.split(': ')[1], QUESTION, TOPICS)
