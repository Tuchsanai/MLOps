from parts import introduction

PART = 1
TITLE = 'ส่วนที่ 1: ทฤษฎี'
QUESTION = 'ข้อผิดพลาดแต่ละแบบแก้ไขด้วยคำสั่งใด'
ANSWER = 'ยังไม่ได้ commit ใช้ git restore, commit แล้วแต่ยังไม่ได้ push ใช้ git reset, push แล้วใช้ git revert ส่วน version ที่พร้อมส่งมอบใช้ git tag'
HINT_ABOUT = 'ส่วนนี้ศึกษาสี่คำสั่ง ได้แก่ `git restore`, `git reset`, `git revert` และ `git tag` ซึ่งตรงกับ LAB 1 ถึง LAB 4 ตามลำดับ'
HINT_STEPS = [
    'เลือกคำสั่งตามสถานะของงาน ทุกหัวข้อมีหน้ากั้น ตารางรูปแบบการใช้งาน แล้วจึงเป็นตัวอย่างทีละเรื่อง ส่วน LAB ใช้สีเขียวอมฟ้า',
]
TOPICS = ['git restore คืนไฟล์ที่ยังไม่ได้ commit', 'git reset ปรับ commit ที่ยังไม่ได้ push',
          'git revert ยกเลิก commit ที่ push แล้ว', 'git tag กำหนด version ที่ส่งมอบ']
STEPS = 1


def render(step):
    return introduction(int(__name__[-2:]), PART, TITLE.split(': ')[1], QUESTION, TOPICS)
