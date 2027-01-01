from art import (LAB, NAVY, THEORY, WHITE, base, boxdraw, cat, clip, code,
                 group, header, ink, pages, part, part_number, path, rayburst, rect,
                 slant, takeaway, txt, use)
from graph import Commit, HISTORY, graph, arrow
from lab import ROUTE
from people import person

TITLE = 'แต่ละ LAB ใช้ทฤษฎีหัวข้อใด?'
QUESTION = 'LAB แต่ละรายการตรงกับทฤษฎีหัวข้อใด'
ANSWER = 'LAB 1 ตรงกับ git restore, LAB 2 ตรงกับ git reset, LAB 3 ตรงกับ git revert และ LAB 4 ตรงกับ git tag'
HINT_ABOUT = 'เชื่อมโยง LAB แต่ละรายการกับหน้าทฤษฎีที่ใช้ และอธิบายจุดเริ่มต้นของ repository ในส่วนปฏิบัติการ'
HINT_STEPS = [
    'เลือกหัวข้อเพื่อเปิดหน้าทฤษฎีนั้นได้ ส่วน `git clone`, `git push` และ `git merge` ทบทวนได้จาก Week 02 และ Week 03',
    'ทุก LAB ใช้โฟลเดอร์ `digit-lab` เดียวกันและทำต่อเนื่องตามลำดับ commit 7 เป็นต้นไปจึงเป็นคนละชุดกับกรณีศึกษาในส่วนทฤษฎี',
]
STEPS = 2
CAPTIONS = [
    'คำสั่งของบทนี้ที่ใช้ใน LAB มีหน้าทฤษฎีรองรับทั้งหมด',
    'LAB เริ่มใหม่จาก 6 commit ของก้อง หมายเลข commit ในส่วนนี้จึงนับใหม่',
]


def references():
    # Find the pages at build time. A title that is gone should fail the build.
    titles = {p.TITLE: i for i, p in enumerate(pages(), 1) if part_number(i) == 1}

    def span(name, first, last=None):
        return name, titles[first], titles[last or first]

    return (
        (span('status, diff และ show', 'จะทราบสถานะของไฟล์ในโฟลเดอร์ได้อย่างไร?'),
         span('ตัวอย่าง git restore', 'ตัวอย่างการใช้ git restore', 'การนำไฟล์มาจาก commit เก่า')),
        (span('git reset', 'ตัวอย่างการใช้ git reset'),
         span('รวม แยก ย้าย', 'จะรวมหรือแยก commit ได้อย่างไร?', 'หาก commit ผิด branch ควรแก้ไขอย่างไร?'),
         span('git reflog', 'หากถอยเกินไป จะกู้คืน commit ได้อย่างไร?')),
        (span('หา commit ที่ผิด', 'commit ใดทำให้ผลการอ่านเปลี่ยนไป?'),
         span('git revert', 'ตัวอย่างการใช้ git revert', 'เหตุใด commit ที่ push แล้วจึงไม่ควรใช้ git reset?'),
         span('conflict', 'เมื่อ git revert เกิด conflict ควรดำเนินการอย่างไร?')),
        (span('git tag', 'การกำหนดและแสดง git tag', 'การส่ง tag ไปยัง GitHub'),
         span('git stash', 'การพักงานด้วย git stash'),
         span('แก้ไข version เดิม', 'จะแก้ไขข้อผิดพลาดใน version ที่ส่งมอบแล้วได้อย่างไร?')),
    )


def topic(x, y, width, name, start, end):
    # Each panel is one large click target.
    d = slant(-width/2, -55, width, 110, 13)
    a = path(d, WHITE, ink, 4, 'class="topic"')
    a += path(f'M{-width/2+15} -53h67l-72 69Z', 'url(#screen)', extra='opacity=".48"')
    a += txt(1, -8, name, 32, 1, NAVY)
    w = 170 if start != end else 130
    a += path(slant(-w/2-4, 4, w, 41, 8), THEORY.tint)
    a += txt(-4, 34, f'หน้า {start}' + (f'–{end}' if start != end else ''), 28, 1)
    return group(group(path(d, ink), 5, 6) + f'<a href="#{start}">{a}</a>', x, y)


def links():
    hint = path(slant(910, 39, 326, 70), THEORY.tint, ink, 4)
    hint += txt(1070, 86, 'คลิกหัวข้อทฤษฎี', 32, 1)
    hint += path('M1192 82l12 49 11 -15 15 17 8 -8 -15 -17 17 -6Z', WHITE, ink, 4)
    hint += cat(884, 86, .37, -7, 'teach', body=False)
    hint += use('paw', 923, 108, .4, 13)
    a = part('link-hint', hint)
    for i, row in enumerate(references()):
        y = 219 + i*140
        d = slant(43, y-55, 396, 110, 15)
        lab = rect(31, y-60, 420, 120, ink)
        lab += path(f'M36 {y-58}h151l-16 116H36Z', LAB.accent)
        lab += txt(116, y+12, f'LAB {i+1}', 32, 1)
        table = next(n for n, p in enumerate(pages(), 1) if p.TITLE == f'รูปแบบการใช้งาน {ROUTE[i]}')
        lab += (f'<a href="#{table}">' + rect(190, y-56, 240, 112, ink)
                + code(305, y-5, ROUTE[i], 32, base) + txt(305, y+36, f'ตาราง หน้า {table}', 28, 1, LAB.accent) + '</a>')
        strip = boxdraw(d, lab, f'lab-{i}', ink, 6, 5)
        strip += group(path('M-48 0L-15 -27V-12H41V12H-15V27Z', LAB.accent, ink, 4), 484, y)
        stride = 1032 / len(row)
        for j, item in enumerate(row):
            strip += topic(542 + (j+.5)*stride - 10, y, stride-20, *item)
        a += part(f'lab-row-{i}', strip, 40*i)
    return a


def team():
    a = rect(10, 145, 1580, 171, LAB.tint)
    a += rect(10, 145, 1580, 171, 'url(#white)')
    a += rayburst(1284, 278, 364, 225, 23, base, seed=47)
    a += person('min', 'smile', 1148, 250, .78, 7)
    a += person('kong', 'smile', 1444, 251, .79, -6)
    a += cat(1286, 260, .64, -4, 'wink')
    a += path(slant(115, 193, 334, 86, 16), ink)
    a += code(282, 252, 'digit-lab', 47, base)
    a += txt(762, 251, 'ใช้ repository เดียวกันทั้ง 4 LAB', 37, 1)
    a = clip('team', 'M10 139H1580V316H10Z', a)
    a += path('M37 316H1572', stroke=ink, w=6)
    a += use('paw', 1214, 312, .59, -12) + use('paw', 1362, 312, .59, 13)
    return a


def history():
    # Keep the actual first-parent links at every LAB boundary, including M.
    # Dashed arrows abbreviate only the interiors of the longer runs.
    spans = ((1, 6), (7, 9), (10, 13), (14, 20), (21, 22))
    nodes = []
    strip = team()
    for i, (start, end) in enumerate(spans):
        x = 212 + 277*i if i < 4 else 1355
        half = 81 if i < 4 else 114
        label = f'LAB {i}' if i else 'ก้องทำไว้'
        strip += path(slant(x-114, 359, 228, 64, 10), LAB.accent if i else '#ffda83', ink, 4)
        strip += txt(x, 405, label, 36, 1)
        strip += code(x, 473, f'{start}–{end}', 34, NAVY)
        strip += path(f'M{x-half} 512v-17h{half*2}v17', stroke=NAVY, w=5)
        suffix = '@lab' if i else ''
        left = Commit(str(start)+suffix, x-half, 578, 37, 22)
        right = Commit(str(end)+suffix, x+half, 578, 37, 22)
        nodes.append(left)
        if i == 4:
            nodes.append(Commit('M@lab', x, 578, 37, 22))
        else:
            color = HISTORY[right.name][2]
            strip += path(f'M{left.x+left.r} 578H{right.x-right.r-26}', stroke=color, w=5,
                          extra='stroke-dasharray="7 10"')
            strip += arrow(right.x-right.r-28, 578, right.x-right.r, 578, color, 5, 16)
        nodes.append(right)
    strip += graph('lab-route', nodes, [])
    return part('repository', boxdraw(slant(37, 158, 1524, 540, 20), strip, 'route', WHITE))


def render(step):
    a = header(TITLE, int(__name__[-2:]), 810, 59, f'{step}/{STEPS}')
    a += links() if step == 1 else history()
    return a + takeaway(CAPTIONS[step-1], 1400, 35, .80)
