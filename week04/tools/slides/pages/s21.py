from divider import divider

SECTION = 'git tag'
TITLE = 'git tag'
QUESTION = 'จะกำหนด version ที่ส่งมอบได้อย่างไร'
ANSWER = 'ศึกษาจาก รูปแบบการใช้งาน, กำหนด เปรียบเทียบ และส่ง tag, พักงานและแก้ไข version เดิม'
HINT_ABOUT = 'หัวข้อนี้ศึกษาการกำหนดชื่อ version และการแก้ไข version ที่ส่งมอบแล้ว ใช้ใน LAB 4'
HINT_STEPS = [
    'แถบด้านล่างแสดงลำดับของสี่หัวข้อ หัวข้อปัจจุบันเป็นสีชมพูเข้ม ทุกหัวข้อเริ่มด้วยตารางรูปแบบการใช้งาน แล้วตามด้วยตัวอย่าง',
]
TOPICS = ['รูปแบบการใช้งาน', 'กำหนด เปรียบเทียบ และส่ง tag', 'พักงานและแก้ไข version เดิม']
STEPS = 1


def render(step):
    return divider(6, int(__name__[-2:]), TITLE, QUESTION, TOPICS)
