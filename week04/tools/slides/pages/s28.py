from art import (NAVY, band, base, boxdraw, cat, circle, exclaim, footer,
                 group, header, hot, ink, light, path, rayburst, rect, slant,
                 sparkle, speech, speed, txt, use)
from release import label

SECTION = 'สรุป'
TITLE = 'ควรใช้คำสั่งใดในแต่ละสถานะ?'
QUESTION = 'เหตุใดการเปลี่ยนแปลงที่ push แล้วจึงใช้คำสั่งต่างจากงานที่อยู่ในเครื่อง'
ANSWER = 'ผู้ร่วมงานอาจมี commit นั้นแล้ว การลบออกจาก history จะทำให้ repository ของแต่ละคนไม่ตรงกัน'
HINT_ABOUT = 'สรุปหลักการเลือกคำสั่งตามสถานะของการเปลี่ยนแปลง ตั้งแต่ Working Directory จนถึง Remote Repository'
HINT_STEPS = [
    'สามช่องแรกเป็นงานที่ยังอยู่ในเครื่อง จึงแก้ไขได้โดยไม่กระทบผู้อื่น ช่องสุดท้าย push แล้ว จึงเพิ่ม commit แทนการปรับ history เมื่อผลถูกต้องแล้วจึงกำหนด version ด้วย `git tag`',
]
STEPS = 1


def illustrations():
    work = rect(-216, -170, 450, 340, 'url(#white)') + cat(32, 2, 1, 6, 'look')
    work += use('paw', 109, 110, 1, -13) + use('laptop', -41, 96, 1.05, -2)
    work += path('M-166 -36l35 22M-172 -6l32 9M-129 -60l17 31', stroke=ink, w=5)
    error = circle(0, 0, 31, hot, ink, 4) + path('M-12 12L12 -12M-12 -12L12 12', stroke=ink, w=7)
    work += group(error, -115, -86, 1.05, -6)

    stage = rect(-219, -170, 440, 340, 'url(#screen)', extra='opacity=".38"')
    stage += cat(-103, 6, .73, 0, 'focus') + use('file', 74, -41, 1.1, 13)
    stage += use('paw', -1, 16, .79, -27) + use('tray', -1, -1)
    stage += path('M4 -124V-80M-5 -91L4 -78L13 -91M164 -88V-44M152 -57L164 -43L176 -57',
                  stroke=ink, w=5.5)

    local = speed(15, 42, 98, 382, 54, ink, width=1.35) + cat(-62, -5, .94, -6, 'wink')
    local += use('snapshot', 53, 28, 1.03, 10)
    local += use('paw', -45, 93, .78, 27) + use('paw', 141, 91, .78, -42)
    local += sparkle(114, -111, 34, hot, 8) + sparkle(150, -78, 18, base, -6)

    remote = rect(-210, -160, 420, 330, 'url(#dot)', extra='opacity=".39"')
    remote += rayburst(0, 40, 294, 195, 19, base, seed=25)
    remote += use('min', -95, -46, .88, 7) + use('kong', 105, -46, .86, -6)
    remote += cat(4, 42, .495, 3, 'worry') + use('screen-base', 6, 143, .86, -2)
    remote += use('paw', -94, 84, .6, -9) + use('paw', 85, 84, .6, 11)
    remote += exclaim(9, -89, .57, 7, base) + group(error, -16, 119, .79, 4)
    return work, stage, local, remote


def render(step):
    a = header(TITLE, int(__name__[-2:]), 987, 68)
    cases = (
        (224, 352, 'Working Directory', 'แก้ไขไฟล์ ยังไม่ได้ stage', 'git restore'),
        (598, 366, 'Staging Area', 'stage แล้ว ยังไม่ได้ commit', 'git restore --staged'),
        (982, 364, 'Local Repository', 'commit แล้ว ยังไม่ได้ push', 'git reset'),
        (1366, 368, 'Remote Repository', 'push แล้ว', 'git revert'),
    )
    for i, (inside, (cx, w, area, state, command)) in enumerate(zip(illustrations(), cases)):
        d = f'M{-w//2+11} -151h{w}l-22 302h{-w}Z'
        cell = txt(0, -181, area, 34, 1, maxw=w)
        cell += boxdraw(d, inside, f'case-{i}', (light, base, light, hot)[i])
        cell += txt(-1, 218, state, 28, maxw=w+4)
        remote = i == 3
        cell += band(-w//2-4, 248, w+8, 70, command, 32, hot if remote else NAVY,
                     ink if remote else base, 12, 4 if remote else 0, 330 if i == 1 else 0)
        a += group(cell, cx, 378)

    a += footer()
    a += speech(46, 755, 951, 'เมื่อ push แล้ว ควรใช้ git revert เพื่อรักษา history เดิม', 31, .82)
    a += path(slant(1040, 758, 441, 102, 14), NAVY, ink, 5)
    a += label('git tag', 1125, 809, w=214, h=78, fs=33, angle=-5)
    a += txt(1350, 800, 'เมื่อ version', 31, 1, base)
    a += txt(1350, 837, 'พร้อมส่งมอบ', 31, 1, base)
    return a
