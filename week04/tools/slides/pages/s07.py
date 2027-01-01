from pages.s05 import ROWS
from walk import walkthrough

TITLE = 'ตัวอย่างการใช้ git restore'
QUESTION = 'ก่อนใช้ git restore ควรตรวจสอบด้วยคำสั่งใด'
ANSWER = 'git status และ git diff เพราะการแก้ไขที่ไม่เคย stage หรือ commit เมื่อยกเลิกแล้วกู้คืนไม่ได้'
HINT_ABOUT = 'ศึกษาสามรูปแบบแรกตามลำดับในตาราง ซึ่งใช้กับงานที่ยังไม่ได้ commit ส่วน `--source` อยู่ในหน้าถัดไป'
HINT_STEPS = [
    '`10110 Khlong Toei` ผ่าน `git add` แล้วจึงคงอยู่ ส่วน `99999 Test` ถูกยกเลิก เนื่องจากคำสั่งคืนไฟล์จาก Staging Area',
    'เครื่องหมายจุดแทน directory ปัจจุบัน การแก้ไขที่ยังไม่ได้ stage ของไฟล์ที่ Git ติดตามจึงถูกยกเลิกทั้งหมด',
    'การ์ดย้ายจาก Staging Area กลับไปยัง Working Directory โดยเนื้อหาไม่เปลี่ยน ทิศทางตรงข้ามกับ `git add`',
]
CAPTIONS = [
    'ยกเลิกเฉพาะส่วนที่ยังไม่ได้ stage การเปลี่ยนแปลงใน Staging Area คงอยู่',
    'ยกเลิกการแก้ไขที่ยังไม่ได้ stage ของทุกไฟล์ใน directory ปัจจุบัน',
    'memo.txt ออกจาก Staging Area โดยไฟล์ยังอยู่ใน Working Directory',
]
STEPS = 3

render = walkthrough(TITLE, int(__name__[-2:]), 'restore', ROWS[:STEPS], CAPTIONS, total=len(ROWS))
