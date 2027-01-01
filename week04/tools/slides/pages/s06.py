from art import (NAVY, base, boxdraw, cat, chevron, code, header, hot, ink,
                 light, part, path, rayburst, slant, sparkle, takeaway, txt, use)
from inspect_areas import (COLORS, COMMANDS, DIFF, GROUPS, SHOW, STAT,
                           folder, marker, panels)
from zones import GOLD, MINT

TITLE = 'จะทราบสถานะของไฟล์ในโฟลเดอร์ได้อย่างไร?'
QUESTION = 'หากต้องการดูเนื้อหาที่ stage แล้ว ควรใช้คำสั่งใด'
ANSWER = 'git diff --staged ซึ่งเปรียบเทียบ Staging Area กับ commit ล่าสุด ส่วน git diff ที่ไม่ระบุตัวเลือกแสดงเฉพาะส่วนที่ยังไม่ได้ stage'
HINT_ABOUT = 'เริ่มจากภาพรวมของไฟล์ในโฟลเดอร์ แล้วใช้ `git status` ตรวจสอบสถานะ จากนั้นดูเนื้อหาที่เปลี่ยนด้วย `git diff` และ `git show`'
HINT_STEPS = [
    'ในภาพแสดงเฉพาะไฟล์ที่กำลังทำงานอยู่ จากชื่อไฟล์เพียงอย่างเดียว ยังไม่ทราบว่าไฟล์ใดถูกแก้ไข หรือไฟล์ใดพร้อม commit',
    '`git add` เก็บสำเนาของ `postcodes.txt` ไว้ใน Staging Area โดยไฟล์ในโฟลเดอร์ยังอยู่ ส่วน commit 6 ยังเป็นเนื้อหาก่อนแก้ไข',
    '`Changes to be committed` คือ stage แล้ว `Changes not staged` คือแก้ไขแต่ยังไม่ stage `Untracked files` คือไฟล์ใหม่ที่ Git ยังไม่ติดตาม',
    'เครื่องหมาย `+` คือบรรทัดที่เพิ่ม ผลแสดงเฉพาะ `README.md` เนื่องจาก `postcodes.txt` ผ่าน `git add` แล้ว และ `memo.txt` ยังไม่ถูกติดตาม',
    'ระบุรหัส commit ต่อท้ายเพื่อดูว่า commit นั้นแก้ไขบรรทัดใด ใช้ยืนยันสาเหตุเมื่อพบ commit ที่ผิดพลาด',
    '`1 file changed` คือจำนวนไฟล์ และ `1 insertion(+)` คือจำนวนบรรทัดที่เพิ่ม ตัวเลือกนี้ใช้กับ `git diff` ได้เช่นกัน',
]
CAPTIONS = [
    'โฟลเดอร์ digit-lab มีไฟล์ที่กำลังทำงานอยู่สามไฟล์',
    'สถานะต่างกัน เพราะการเปลี่ยนแปลงของแต่ละไฟล์อยู่คนละพื้นที่',
    'git status บอกสถานะของแต่ละไฟล์ และพื้นที่ที่ไฟล์อยู่',
    'git diff แสดงบรรทัดที่แก้ไขแต่ยังไม่ได้ stage',
    'git show แสดงสิ่งที่ commit นั้นเปลี่ยนแปลง',
    '--stat แสดงเฉพาะชื่อไฟล์และจำนวนบรรทัดที่เปลี่ยน',
]
STEPS = 6


def status():
    a = ''
    labels = ('stage แล้ว', 'แก้ไข ยังไม่ stage', 'ไฟล์ใหม่')
    for n, (heading, filename) in enumerate(GROUPS, 1):
        y = 508 + (n-1)*76
        width = 14.5 * len(heading)
        a += marker(n, 808, y+5)
        a += code(857, y, heading, 28, COLORS[n-1], anchor='start', width=width)
        a += txt(857+width+16, y, labels[n-1], 27, fill=COLORS[n-1], anchor='start')
        a += code(887, y+33, filename.strip(), 29, base, anchor='start')
    return a


def contents(step):
    # Only the lines that answer the question: the patch without Git's file header.
    rows = {2: DIFF[-3:], 3: [SHOW[4].strip(), SHOW[-1]], 4: STAT}[step]
    size, gap = (31, 53) if step == 4 else (38, 62)
    a = ''
    for i, row in enumerate(rows):
        color = MINT if row.startswith('+') else GOLD if step != 2 and not i else base
        y = 588 + (i-(len(rows)-1)/2)*gap
        a += code(798, y, row, size, color, anchor='start', maxw=734)
    return a


def console(step):
    command = COMMANDS[step-1]
    a = path('M29 449H732L707 710H29Z', NAVY) + chevron(700, 579, light)
    a += rayburst(384, 553, 178, 111, 17, hot, inner=.75)
    a += cat(384, 549, .54, -5, 'inspect' if step == 1 else 'check', key='reader')
    a += sparkle(257, 529, 25, GOLD) + sparkle(234, 561, 15, base)
    a += path('M33 608H719L707 710H33Z', NAVY)
    a += use('paw', 321, 604, .54, -14)
    a += part('command', code(379, 668, command, 30 if step == 4 else 39, base, maxw=620))
    a += part('result', status() if step == 1 else contents(step), delay=105 if step == 1 else 0)
    return boxdraw(slant(32, 457, 1521, 244), a, 'content-console', ink, shadow=7)


def render(step):
    a = header(TITLE, int(__name__[-2:]), 1188, 56, f'{step}/{STEPS}')
    if step >= 3:
        a += console(step - 2)
    a += folder() if step == 1 else panels(step)
    return a + takeaway(CAPTIONS[step-1], 1380, 36, .76)
