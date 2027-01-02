from art import header, light, takeaway
from cases import CLEAN, after_add, every_file, one_file, page, printed, project, scopes, strip
from divider import subject
from resets import typed
from zones import MINT

TITLE = 'การยกเลิกการแก้ไขไฟล์'
QUESTION = 'git restore postcodes.txt กับ git restore . ต่างกันอย่างไร'
ANSWER = 'แบบแรกยกเลิกการแก้ไขเฉพาะไฟล์ที่ระบุ แบบที่สองยกเลิกทุกไฟล์ใน directory ปัจจุบัน'
HINT_ABOUT = 'สองแถวแรกของตาราง: เริ่มจากไฟล์ของ commit 6 เกิดการแก้ไขผิด แล้วใช้ `git restore` ให้ไฟล์กลับมาเหมือนเดิม'
HINT_STEPS = [
    'หน้ากั้น: หัวข้อ git restore แบ่งเป็นสามเรื่องตามพื้นที่ที่เกี่ยวข้อง แถบด้านล่างแสดงเรื่องที่กำลังศึกษา',
    'ตรงกับขั้นแรกของหน้า 3 คือโครงการมี 6 commit ที่ก้องสร้างไว้ `HEAD` ชี้ `main` และ `main` ชี้ commit 6',
    'commit ล่าสุดเก็บไฟล์ชุดนี้ไว้ เมื่อยังไม่มีการแก้ไขใหม่ ทั้งสามพื้นที่จึงเหมือนกัน นี่คือความหมายของป้าย เหมือน commit 6',
    'หลัง commit แล้ว Staging Area ยังมีสำเนาของไฟล์อยู่ เมื่อยังไม่มีการแก้ไขใหม่ ไฟล์ทั้งสามพื้นที่จึงเหมือนกัน',
    'สองบรรทัดสุดท้ายเป็นข้อมูลผิดและยังไม่ได้ `git add` ใช้ `git diff` ดูบรรทัดที่เพิ่ม เครื่องหมาย `+` คือบรรทัดใหม่',
    'คำสั่งนี้ไม่ได้ระบุ `--source` Git จึงนำไฟล์มาจาก Staging Area (กรอบสีเหลือง) ไฟล์อื่นไม่เปลี่ยนแปลง',
    'ไฟล์ใน Staging Area ยังเหมือน commit 6 จึงเห็นผลเหมือนนำไฟล์มาจาก commit โดยตรง',
    'commit 6 มี 3 บรรทัด ส่วน Staging Area มี `10110 Khlong Toei` เพิ่มมา บรรทัด `99999 Test` อยู่ใน Working Directory เท่านั้น',
    '`git restore` คงบรรทัดที่ stage ไว้และลบเฉพาะบรรทัดที่เพิ่มภายหลัง ทดลองได้ใน LAB 1 ขั้น 5',
    'เริ่มจาก commit 6 อีกครั้ง คราวนี้พิจารณาสองไฟล์พร้อมกัน',
    '`git status` แสดงว่า `README.md` ถูกแก้ไข (modified) และ `postcodes.txt` ถูกลบ (deleted)',
    'เครื่องหมายจุดแทนทุกไฟล์ที่ Git ติดตามใน directory ปัจจุบันและ directory ย่อย จึงไม่ต้องพิมพ์ชื่อทีละไฟล์',
    'ไฟล์ที่ถูกลบกลับมาด้วย ส่วนไฟล์ใหม่ที่ไม่เคย `git add` จะไม่เปลี่ยนแปลง ควรใช้ `git status` ตรวจสอบก่อนทุกครั้ง',
]
CAPTIONS = [
    'ก่อนเริ่มตัวอย่าง: โครงการมาถึง commit 6 แล้ว',
    'ยังไม่ได้แก้ไขอะไร ไฟล์ทั้งสามแห่งจึงเหมือน commit 6',
    'เริ่มต้น: postcodes.txt เหมือนกับที่เก็บไว้ใน commit 6',
    'แก้ไฟล์ผิดไปสองบรรทัด ต้องการให้กลับเป็นเหมือนเดิม',
    'ใช้ git restore ตามด้วยชื่อไฟล์ เพื่อนำไฟล์มาจาก Staging Area',
    'ไฟล์ที่กลับมา นำมาจาก Staging Area ไม่ใช่ Local Repository',
    'คราวนี้เพิ่ม Khlong Toei แล้ว git add จากนั้นจึงเพิ่มบรรทัดที่ผิด',
    'git restore คืนฉบับที่ git add ไว้ จึงยังมี Khlong Toei แต่ไม่มี Test',
    'เริ่มตัวอย่างใหม่ที่ commit 6 โดยไม่มีงานค้าง',
    'คราวนี้ผิดหลายไฟล์: README.md แก้ผิด และ postcodes.txt ถูกลบ',
    'ใช้จุดแทนชื่อไฟล์ หมายถึงทุกไฟล์',
    'ทุกไฟล์กลับมาครบ โดยนำมาจาก Staging Area เช่นกัน',
]
STEPS = 13


def terminal(row, beat):
    if row == 1 and beat == 5:
        return typed("echo '10110 Khlong Toei' >> postcodes.txt", 'git add postcodes.txt',
                     "echo '99999 Test' >> postcodes.txt")
    if beat > 2:
        return strip(*scopes(row))
    section = ('use file', 'use dot')[row-1]
    if beat == 1:
        return strip('git status', rows=printed(section, 'git status', CLEAN), colors=(MINT,), out=420)
    if row == 1:
        return strip('git diff', rows=printed(section, 'git diff', '+0', '+9'), colors=(light, light), out=420)
    return strip('git status', rows=printed(section, 'git status', 'modified', 'deleted', occurrence=2),
                 colors=(light, light), out=420)


def render(step):
    if step == 1:
        return subject(1, int(__name__[-2:]))
    if step <= 3:
        a = header('ตอนนี้โครงการอยู่ที่ commit ใด?', int(__name__[-2:]), 1010, 62, f'{step}/{STEPS}')
        return a + project(step-1) + takeaway(CAPTIONS[step-2], 1400, 36, .78)
    if step <= 9:
        row, beat = 1, step-3
        body = one_file(beat) if beat <= 4 else after_add(beat-4)
    else:
        row, beat = 2, step-9
        body = every_file(beat)
    return page(TITLE, int(__name__[-2:]), step, STEPS, row, body + terminal(row, beat), CAPTIONS[step-2])
