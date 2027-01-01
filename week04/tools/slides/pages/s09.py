from divider import divider

SECTION = 'git reset'
TITLE = 'git reset'
QUESTION = 'จะปรับ commit ที่ยังไม่ได้ push ได้อย่างไร'
ANSWER = 'ศึกษาจาก รูปแบบการใช้งาน, --soft, --mixed และ --hard, รวม แยก ย้าย และกู้คืน commit'
HINT_ABOUT = 'หัวข้อนี้ศึกษาการปรับ history ที่ยังอยู่เฉพาะใน Local Repository ใช้ใน LAB 2'
HINT_STEPS = [
    'แถบด้านล่างแสดงลำดับของสี่หัวข้อ หัวข้อปัจจุบันเป็นสีชมพูเข้ม ทุกหัวข้อเริ่มด้วยตารางรูปแบบการใช้งาน แล้วตามด้วยตัวอย่าง',
]
TOPICS = ['รูปแบบการใช้งาน', '--soft, --mixed และ --hard', 'รวม แยก ย้าย และกู้คืน commit']
STEPS = 1


def render(step):
    return divider(4, int(__name__[-2:]), TITLE, QUESTION, TOPICS)
