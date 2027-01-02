import forms
from cases import page
from divider import subject
from tags import shelve

TITLE = 'การพักงานด้วย git stash'
QUESTION = 'หลังใช้ git stash pop งานที่เคย stage ไว้จะอยู่ในพื้นที่ใด'
ANSWER = 'อยู่ใน Working Directory ต้องใช้ git add อีกครั้ง หากต้องการคงสถานะ stage ให้ใช้ git stash pop --index'
HINT_ABOUT = 'พักงานที่ยังไม่เสร็จไว้ก่อน เพื่อย้ายไปแก้ไข version เดิม แล้วจึงนำงานกลับมาทำต่อ'
HINT_STEPS = [
    'เรื่องที่สี่: ลูกค้าแจ้งข้อผิดพลาดใน `v1.0` ระหว่างที่มินกำลังทำงานรุ่นถัดไปอยู่',
    'ตารางรูปแบบการใช้งานของ `git stash` ทั้งห้ารูปแบบ ตัวอย่างถัดไปเดินตามลำดับนี้',
    'มินสร้าง commit N ต่อจาก R แล้ว `main` จึงเลื่อนไป แต่ `v1.0` ยังอยู่ที่ R ส่วน `memo.txt` เป็นไฟล์ใหม่ที่ยังไม่เคย `git add`',
    'การแก้ไขใน `postcodes.txt` ย้ายไปยัง stash แต่ `memo.txt` ยังอยู่ เนื่องจากเป็นไฟล์ที่ Git ยังไม่ติดตาม',
    'เริ่มจากงานค้างชุดเดิม `-u` ย่อมาจาก include-untracked จึงพักไฟล์ใหม่ไปด้วย',
    'กลับมาที่งานที่พักไว้ด้วย `git stash` ในขั้น 4 คำสั่ง `git stash list` แสดงรายการล่าสุดเป็น `stash@{0}` โดยไม่เปลี่ยนไฟล์',
    'ข้อความ `Dropped` แสดงว่ารายการถูกลบหลังนำงานกลับมาสำเร็จ หากเกิด conflict รายการจะยังอยู่ใน stash',
    'เริ่มจากรายการในขั้น 6 อีกครั้ง เลือก `drop` แทน `pop` เมื่อไม่ต้องการงานนั้นแล้ว ควรตรวจด้วย `git stash list` ก่อน',
]
CAPTIONS = [
    'Git ไม่ยอมให้ย้ายไปที่ v1.0 เพราะงานค้างใน postcodes.txt จะถูกเขียนทับ',
    'git stash พักงานที่แก้ไว้ ไฟล์กลับไปเหมือน commit N',
    'อีกแบบหนึ่ง: ถ้าต้องการพักไฟล์ใหม่ด้วย ให้เพิ่ม -u',
    'ต่อจาก git stash: ใช้ git stash list ดูรายการที่พักไว้',
    'เมื่อแก้ version เดิมเสร็จ ใช้ git stash pop นำงานกลับมา',
    'อีกทางหนึ่ง: ถ้าไม่ต้องการงานนั้นแล้ว ใช้ git stash drop',
]
STEPS = 8

ROWS = [
    ('git stash', '', 'จัดเก็บการแก้ไขของไฟล์ที่ Git ติดตาม'),
    ('git stash -u', '', 'จัดเก็บรวมไฟล์ใหม่ที่ Git ยังไม่ติดตาม'),
    ('git stash list', '', 'แสดงรายการที่จัดเก็บไว้'),
    ('git stash pop', '', 'นำรายการล่าสุดกลับมา\nและลบออกจากรายการ'),
    ('git stash drop', '', 'ลบรายการล่าสุดโดยไม่นำกลับมา'),
]
REMINDER = 'git stash เป็นการจัดเก็บชั่วคราวในเครื่อง งานที่เสร็จแล้วควรสร้างเป็น commit'



def render(step):
    number = int(__name__[-2:])
    if step == 1:
        return subject(4, number, 'tag')
    if step == 2:
        return forms.summary(TITLE, number, forms.stash, ROWS, REMINDER, f'{step}/{STEPS}')
    return page(TITLE, number, step, STEPS, max(step-3, 1), shelve(step-2), CAPTIONS[step-3], 'stash', ROWS)
