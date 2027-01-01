from divider import divider

SECTION = 'git restore'
TITLE = 'git restore'
QUESTION = 'จะยกเลิกการแก้ไขที่ยังไม่ได้ commit ได้อย่างไร'
ANSWER = 'ศึกษาจาก รูปแบบการใช้งาน, ตรวจสอบสถานะของไฟล์, ตัวอย่าง 5 รูปแบบ'
HINT_ABOUT = 'หัวข้อนี้ศึกษาการแก้ไขข้อผิดพลาดที่เกิดขึ้นก่อนการสร้าง commit ใช้ใน LAB 1'
HINT_STEPS = [
    'แถบด้านล่างแสดงลำดับของสี่หัวข้อ หัวข้อปัจจุบันเป็นสีชมพูเข้ม ทุกหัวข้อเริ่มด้วยตารางรูปแบบการใช้งาน แล้วตามด้วยตัวอย่าง',
]
TOPICS = ['รูปแบบการใช้งาน', 'ตรวจสอบสถานะของไฟล์', 'ตัวอย่าง 5 รูปแบบ']
STEPS = 1


def render(step):
    return divider(3, int(__name__[-2:]), TITLE, QUESTION, TOPICS)
