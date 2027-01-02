from cases import page
from divider import subject
from pages.s16 import ROWS
from reverts import clash

TITLE = 'การแก้ไข conflict'
QUESTION = 'ขั้นตอนนี้ต่างจาก conflict ของ git merge ใน Week 03 อย่างไร'
ANSWER = 'การแก้ไขไฟล์เหมือนกัน แต่ git merge จบด้วย git commit ส่วน git revert จบด้วย git revert --continue'
HINT_ABOUT = 'สองแถวสุดท้ายของตาราง: เมื่อเกิด conflict เลือกได้สองทาง คือแก้ไขแล้วทำต่อ หรือยกเลิกแล้วกลับสู่สถานะเดิม'
HINT_STEPS = [
    'เรื่องที่สี่: conflict เกิดเมื่อบรรทัดที่ต้องลบอยู่ติดกับบรรทัดที่เพิ่มภายหลัง',
    'commit 5 เพิ่ม `10500 Bang Rak` ต่อมา commit 7 และ 9 เพิ่มบรรทัดต่อท้ายติดกัน',
    'ส่วนเหนือ `=======` คือเนื้อหาปัจจุบัน ส่วนใต้คือเนื้อหาก่อนมี commit 5 จึงว่าง ต้องเลือกว่าจะคงบรรทัดใดไว้',
    'ลบ `10500 Bang Rak` และเครื่องหมาย conflict ทั้งสามบรรทัด บันทึกไฟล์แล้วดูสองบรรทัดท้ายจาก commit 7 และ 9 ด้วย `cat`',
    '`git add` บอก Git ว่าแก้ไขแล้ว และ `git revert --continue` สร้าง commit C ให้ ไม่ต้องใช้ `git commit`',
    'อีกทางเลือกหนึ่ง เริ่มจาก conflict เดียวกัน ใช้เมื่อยังไม่พร้อมแก้ไขหรือระบุ commit ผิด',
    'ไฟล์และ `main` กลับสู่สถานะก่อนใช้ `git revert` จึงลองใหม่ภายหลังได้',
]
CAPTIONS = [
    'เริ่มที่ commit 9: ต้องการยกเลิก Bang Rak ที่ commit 5 เพิ่มไว้',
    'Git หยุดรอ เพราะไม่แน่ใจว่าจะเก็บบรรทัดใด',
    'แก้ไฟล์แล้วบันทึก ตรวจว่าไม่มี Bang Rak แต่ยังมี Khlong Toei และ Phaya Thai',
    'ทางที่ 1: git add แล้ว git revert --continue ได้ commit C',
    'อีกทางหนึ่ง: ย้อนไปตอนเกิด conflict ในขั้น 3 แต่ยังไม่พร้อมแก้ไข',
    'ทางที่ 2: git revert --abort กลับไปเหมือนก่อนเริ่ม',
]
STEPS = 7


def render(step):
    number = int(__name__[-2:])
    if step == 1:
        return subject(4, number, 'revert')
    return page(TITLE, number, step, STEPS, 4 if step < 6 else 5, clash(step-1), CAPTIONS[step-2], 'revert', ROWS, fit=False)
