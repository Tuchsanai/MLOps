from art import header, takeaway
from cases import page, project
from divider import subject
from pages.s16 import ROWS
from reverts import cancel

TITLE = 'การยกเลิก commit ที่ผิด'
QUESTION = 'เหตุใด commit 9 จึงอ่านผิดด้วย ทั้งที่เพิ่มเพียงพื้นที่ Phaya Thai'
ANSWER = 'commit 9 พัฒนาต่อจาก commit 8 จึงมี code ที่ผิดพลาดรวมอยู่ด้วย'
HINT_ABOUT = 'แถวแรกของตาราง: หา commit ที่เป็นสาเหตุ แล้วใช้ `git revert` สร้าง commit ใหม่ที่ยกเลิกผลของ commit นั้น'
HINT_STEPS = [
    'หน้ากั้น: หัวข้อ git revert แบ่งเป็นสี่เรื่อง แถบด้านล่างแสดงเรื่องที่กำลังศึกษา',
    'โครงการเดินหน้าจาก commit 6 มาถึง commit 9 แล้ว ต่างจากหัวข้อ git reset ตรงที่ commit เหล่านี้ push ไปแล้ว',
    'จดหมายจ่าหน้า 10520 แต่โปรแกรมอ่านเป็น 10530 และอ่านผิดเพิ่มจาก 6 เป็น 56 ตัว ยังไม่ทราบว่าเริ่มผิดที่ commit ใด',
    'ดูรหัสจาก `git log --oneline` ในเครื่อง รหัสอาจต่างจาก `7b804db` ในตัวอย่างนี้ `--detach` ทำให้ HEAD ชี้ commit 8 โดยตรง ส่วน `main` ยังชี้ 9',
    'commit 7 ให้ผลถูกต้อง แต่ commit 8 ผิด ผลลัพธ์จึงเริ่มเปลี่ยนที่ commit 8',
    '`git switch main` นำ HEAD กลับมาก่อน แล้ว `git show` แสดงบรรทัดที่ commit 8 เพิ่ม ซึ่งตัดหมึกที่จางออกมากเกินไป',
    'ระบุรหัสของ commit ที่ต้องการยกเลิก ไม่ใช่ commit ที่ต้องการกลับไป ถ้า editor เปิดขึ้น ให้กด Ctrl+X เพื่อใช้ข้อความที่ Git เตรียมไว้',
    'commit R นำบรรทัดที่ commit 8 เพิ่มออก ส่วน commit 8 และ 9 ยังอยู่ใน history ครบ',
    'อ่านได้ 10520 ถูกต้อง และงานใน commit 9 ไม่หาย เพราะยกเลิกเฉพาะผลของ commit 8',
]
CAPTIONS = [
    'โครงการมาถึง commit 9 และส่งให้ทีมแล้ว',
    'ที่ commit 9 โปรแกรมอ่าน 10520 เป็น 10530',
    'ย้าย HEAD ไปลองที่ commit 8 ยังอ่านผิด',
    'ลองที่ commit 7 อ่านถูก แสดงว่าเริ่มผิดที่ commit 8',
    'กลับมาที่ main แล้วดูว่า commit 8 เปลี่ยนอะไร',
    'ใช้ git revert ตามด้วยรหัสของ commit ที่ต้องการยกเลิก',
    'ได้ commit R ที่ทำตรงข้ามกับ commit 8 โดยไม่มี commit ใดหายไป',
    'อ่านถูกต้องแล้ว และงานใน commit 9 ยังอยู่ครบ',
]
STEPS = 9


def render(step):
    number = int(__name__[-2:])
    if step == 1:
        return subject(1, number, 'revert')
    if step == 2:
        a = header('ตอนนี้โครงการอยู่ที่ commit ใด?', number, 1010, 62, f'{step}/{STEPS}')
        a += project(1, ('ตอนนี้โครงการมี 9 commit', 'push ขึ้น GitHub แล้ว และก้องรับไปแล้ว',
                         'จึงไม่ควรใช้ git reset แบบหัวข้อที่แล้ว'), count=9)
        return a + takeaway(CAPTIONS[0], 1400, 36, .78)
    return page(TITLE, number, step, STEPS, 1, cancel(step-2), CAPTIONS[step-2], 'revert', ROWS)
