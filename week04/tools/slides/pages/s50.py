from divider import divider

SECTION = 'ปิดบท'
TITLE = 'แบบฝึกและสรุปบท'
QUESTION = 'สามารถเลือกคำสั่งได้ด้วยตนเองแล้วหรือไม่'
ANSWER = 'ศึกษาจาก แบบฝึก 5 สถานการณ์, สรุป Git ทั้งสามสัปดาห์'
HINT_ABOUT = 'หัวข้อนี้ทบทวนการเลือกคำสั่ง และเชื่อมโยงเนื้อหา Git ทั้งสามสัปดาห์'
HINT_STEPS = [
    'คำถามบนหน้านี้ใช้ประเมินความเข้าใจหลังจบ LAB ทั้งสี่ รายการย่อยแสดงลำดับของเนื้อหา',
]
STEPS = 1
TOPICS = ['แบบฝึก 5 สถานการณ์', 'สรุป Git ทั้งสามสัปดาห์']


def render(step):
    return divider(8, int(__name__[-2:]), TITLE, QUESTION, TOPICS)
