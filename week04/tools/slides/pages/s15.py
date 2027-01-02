from divider import divider

SECTION = 'git revert'
TITLE = 'git revert'
QUESTION = 'จะยกเลิก commit ที่ push แล้วได้อย่างไร'
ANSWER = 'ศึกษาจาก หา commit ที่ผิดแล้วยกเลิก, นำกลับมาและตรวจสอบ, แก้ไข conflict'
HINT_ABOUT = 'หัวข้อนี้ศึกษาการยกเลิกผลของ commit ที่ผู้ร่วมงานอาจรับไปแล้ว ใช้ใน LAB 3'
HINT_STEPS = [
    'แถบด้านล่างแสดงลำดับของสี่หัวข้อ หัวข้อปัจจุบันเป็นสีชมพูเข้ม ทุกหัวข้อเริ่มด้วยตารางรูปแบบการใช้งาน แล้วตามด้วยตัวอย่าง',
]
TOPICS = ['หา commit ที่ผิดแล้วยกเลิก', 'นำกลับมาและตรวจสอบ', 'แก้ไข conflict']
STEPS = 1


def render(step):
    return divider(5, int(__name__[-2:]), TITLE, QUESTION, TOPICS)
