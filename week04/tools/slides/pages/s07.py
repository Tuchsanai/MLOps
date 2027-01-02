from art import base, light
from cases import page, printed, scopes, staged, strip
from divider import subject
from zones import GOLD, MINT

TITLE = 'การนำไฟล์ออกจาก Staging Area'
QUESTION = 'หลังใช้ git restore --staged memo.txt ไฟล์ memo.txt ยังอยู่ในโฟลเดอร์หรือไม่'
ANSWER = 'ยังอยู่ และเนื้อหาไม่เปลี่ยน คำสั่งนี้นำออกจาก Staging Area เท่านั้น'
HINT_ABOUT = 'แถวที่สามของตาราง: ใช้ `--staged` เมื่อ `git add` ไฟล์ที่ยังไม่ต้องการ commit โดยไฟล์ในโฟลเดอร์ไม่เปลี่ยน'
HINT_STEPS = [
    'เรื่องที่สอง: เปลี่ยนจากไฟล์ในโฟลเดอร์ มาเป็นไฟล์ที่ผ่าน `git add` แล้วและรออยู่ใน Staging Area',
    '`postcodes.txt` คือไฟล์ที่ต้องการ commit ส่วน `memo.txt` เป็นบันทึกส่วนตัว ซึ่งไม่ควรอยู่ในโครงการ',
    '`git add .` ส่งทุกไฟล์ที่เปลี่ยนแปลงไปแทนสำเนาเดิมใน Staging Area `memo.txt` จึงเข้าไปอยู่ใน Staging Area ด้วย',
    'ไฟล์ใต้ `Changes to be committed` คือไฟล์ที่จะเข้าไปอยู่ใน commit ถัดไป',
    '`--staged` ระบุว่าให้คำสั่งมีผลที่ Staging Area ไม่ใช่ไฟล์ในโฟลเดอร์',
    '`--staged` ปรับ Staging Area ให้ตรงกับ `HEAD` ซึ่งไม่มี `memo.txt`',
    '`Untracked files` คือไฟล์ที่ Git ยังไม่ติดตาม `memo.txt` จึงไม่เข้าไปอยู่ใน commit ถัดไป',
]
CAPTIONS = [
    'ยังอยู่ที่ commit 6: ต้องการ commit เฉพาะ postcodes.txt ไม่ใช่ memo.txt',
    'แต่ใช้ git add . ทำให้ memo.txt ติดไปด้วย',
    'git status แสดงว่าทั้งสองไฟล์กำลังรอ commit',
    'เพิ่ม --staged เพื่อนำไฟล์ออกจาก Staging Area',
    'memo.txt ออกจาก Staging Area แต่ไฟล์ในโฟลเดอร์ยังอยู่',
    'ตรวจสอบอีกครั้ง: รอ commit เฉพาะ postcodes.txt',
]
STEPS = 7


def terminal(beat):
    if beat == 1:
        return strip()
    if beat == 2:
        return strip('git add .')
    if beat in (4, 5):
        return strip(*scopes(3))
    after = beat == 6
    rows = printed('use staged', 'git status', 'Changes to be committed', 'modified', 'Untracked files' if after else 'new file',
                   *(['memo.txt'] if after else []), occurrence=3 if after else 2)
    if after:
        rows, colors = [f'{rows[0]} {rows[1]}', f'{rows[2]} {rows[3]}'], (MINT, light)
    else:
        colors = (base, MINT, GOLD)
    return strip('git status', rows=rows, colors=colors, out=420)


def render(step):
    if step == 1:
        return subject(2, int(__name__[-2:]))
    return page(TITLE, int(__name__[-2:]), step, STEPS, 3, staged(step-1) + terminal(step-1), CAPTIONS[step-2])
