from parts import introduction

PART = 1
TITLE = 'ส่วนที่ 1: ทฤษฎี'
QUESTION = 'ข้อผิดพลาดแต่ละแบบแก้ไขด้วยคำสั่งใด'
ANSWER = 'เลือกคำสั่งตามสถานะของการเปลี่ยนแปลง คือยังไม่ได้ commit, commit แล้ว หรือ push แล้ว ส่วน version ที่ส่งมอบแล้วกำหนดชื่อด้วย tag'
HINT_ABOUT = 'ส่วนนี้ศึกษาสี่คำสั่ง ได้แก่ `git restore`, `git reset`, `git revert` และ `git tag` ซึ่งตรงกับ LAB 1 ถึง LAB 4 ตามลำดับ'
HINT_STEPS = [
    'ทุกหัวข้อเดินเหมือนกัน คือเริ่มด้วยตารางรูปแบบการใช้งาน แล้วตามด้วยตัวอย่าง แถบสีชมพูระบุส่วนทฤษฎี ส่วน LAB ใช้สีเขียวอมฟ้า',
]
TOPICS = ['git restore คืนไฟล์', 'git reset จัดระเบียบ commit', 'git revert ยกเลิก commit ที่ push แล้ว', 'git tag กำหนด version']
STEPS = 1


def render(step):
    return introduction(int(__name__[-2:]), PART, TITLE.split(': ')[1], QUESTION, TOPICS)
