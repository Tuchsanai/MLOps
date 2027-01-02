from art import header, takeaway
from cases import page, project
from divider import subject
from pages.s22 import ROWS
from tags import name_it

TITLE = 'การกำหนด version'
QUESTION = 'tag ต่างจาก branch อย่างไร'
ANSWER = 'branch เลื่อนตาม commit ใหม่ แต่ tag คงอยู่ที่ commit เดิม จึงเหมาะกับการระบุ version ที่ส่งมอบแล้ว'
HINT_ABOUT = 'สามแถวแรกของตาราง: กำหนดชื่อ version ให้ commit ปัจจุบันและ commit เดิม แล้วแสดงรายชื่อทั้งหมด'
HINT_STEPS = [
    'หน้ากั้น: หัวข้อ git tag แบ่งเป็นห้าเรื่อง แถบด้านล่างแสดงเรื่องที่กำลังศึกษา',
    'ต่อจากหัวข้อ git revert ซึ่ง commit R ยกเลิกผลของ commit 8 แล้ว จึงมีทั้งหมด 10 commit',
    'ก่อนกำหนด version ควรตรวจว่าไม่มีงานค้างและโปรแกรมทำงานถูกต้อง',
    '`-a` สร้าง tag ที่บันทึกผู้สร้างและวันที่ ส่วน `-m` คือข้อความอธิบาย version นั้น',
    'tag เป็นชื่อที่ติดกับ commit เดียวและไม่เลื่อนตาม commit ใหม่ ต่างจาก `main`',
    'commit 6 คือ commit สุดท้ายที่ก้องทำไว้ จึงกำหนดชื่อย้อนหลังได้โดยระบุรหัส',
    '`main` และ HEAD ยังอยู่ที่ commit R ไฟล์ในโฟลเดอร์ไม่เปลี่ยน เพราะ tag เป็นเพียงชื่อ',
    '`git tag` แสดงเฉพาะชื่อ ส่วน `-n` แสดงข้อความกำกับด้วย จึงทราบว่าแต่ละ version คืออะไร',
]
CAPTIONS = [
    'กลับมาที่ commit R จากหน้า 17 ซึ่ง push แล้วในหน้า 18',
    'ตรวจก่อนส่งมอบ: โปรแกรมอ่านถูกต้อง',
    'ใช้ git tag -a ตามด้วยชื่อ version และข้อความ',
    'commit R มีชื่อว่า v1.0 แล้ว',
    'ต้องการตั้งชื่อให้งานของก้องด้วย จึงระบุรหัสของ commit 6',
    'commit 6 มีชื่อว่า v0.1 โดย main ไม่ย้ายไปไหน',
    'ใช้ git tag -n ดูรายชื่อ version ทั้งหมด',
]
STEPS = 8


def render(step):
    number = int(__name__[-2:])
    if step == 1:
        return subject(1, number, 'tag')
    if step == 2:
        a = header('ตอนนี้โครงการอยู่ที่ commit ใด?', number, 1010, 62, f'{step}/{STEPS}')
        a += project(1, ('ตอนนี้โครงการมี 10 commit', 'commit R ยกเลิกผลของ commit 8 แล้ว',
                         'push ขึ้น GitHub แล้ว และพร้อมส่งมอบให้ลูกค้า'), count=10)
        return a + takeaway(CAPTIONS[0], 1400, 36, .78)
    row = 1 if step < 6 else 2 if step < 8 else 3
    return page(TITLE, number, step, STEPS, row, name_it(step-2), CAPTIONS[step-2], 'tag', ROWS)
