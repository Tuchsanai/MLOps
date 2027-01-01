from art import *
from graph import Branch, Commit, Head, badge, connect, node, tag
from lab import WARN, lab_header, panel
from people import person

TITLE = 'การส่งงานให้ผู้ร่วมงานผ่าน GitHub'
QUESTION = 'งานใดได้รับผลกระทบบ้าง'
ANSWER = 'repository ทุกแห่งมี commit 14 แล้ว และ commit 15 กับ 16 พัฒนาต่อจาก commit นั้น'
HINT_ABOUT = 'จำลองการทำงานร่วมกันผ่าน repository สามแห่ง ได้แก่ มิน GitHub และก้อง'
HINT_STEPS = [
    'ลูกศรแสดงทิศทางการส่ง commit มิน push ไปยัง GitHub และก้อง clone จาก GitHub ทั้งสามแห่งจึงมี commit 13 ตรงกัน',
    'หมายเลขในลูกศรคือ commit ที่ส่ง GitHub มีถึง commit 15 ส่วน repository ของก้องยังอยู่ที่ commit 13',
    'ก้อง pull commit 14 และ 15 ก่อน แล้วจึงสร้าง commit 16 ต่อและ push ส่วน repository ของมินยังไม่มี commit 16',
]
GUIDE = ['2', '3ก–3ค', '3ง']
STEPS = len(GUIDE)
CAPTIONS = ['มิน GitHub และก้องมี history ตรงกัน',
            'มิน push commit 14 โดยยังไม่ได้ทดสอบ',
            'หาก commit 14 มีข้อผิดพลาด งานใดได้รับผลกระทบบ้าง']
CENTRES = (287, 800, 1313)
TIPS = ((13, 13, 13), (15, 15, 13), (15, 16, 16))
# (destination, commit) -> (source, delay in ms). None means a local commit.
TRANSFERS = {
    (1, 14): (0, 95), (1, 15): (0, 150),
    (2, 14): (1, 0), (2, 15): (1, 50),
    (2, 16): (None, 295), (1, 16): (2, 420),
}


def portrait(repo, step):
    x = CENTRES[repo]
    a = rect(x-266, 167, 532, 297, hot if repo == 1 else light)
    a += rect(x-266, 167, 532, 297, 'url(#white)', extra='opacity=".68"')
    if repo == 1:
        a += rayburst(x, 305, 285, 177, 19, base, seed=11)
        a += cat(x, 318, .79, 3, ['wink', 'look', 'curious'][step-1], key='host')
    else:
        left = repo == 0
        actor = 'min' if left else 'kong'
        cx = 191 if left else 1403
        pose = (['smile', 'neutral', 'curious'] if left else ['smile', 'neutral', 'smile'])[step-1]
        a += person(actor, pose, cx, 303, 1.03, 5 if left else -5, key=actor)
        a += use('laptop', cx+(17 if left else -9), 441, .85, -4)
        if step == 1:
            a += part(actor+'-good', sparkle(cx+(114 if left else -116), 217, 24, WARN, 6))
        if pose == 'curious':
            a += part('doubt', group(txt(0, 20, '?', 68, 1, hot, stroke=ink, sw=6), 319, 233, 1, 12))
    a += rect(x-267, 445, 534, 270, WHITE, ink, 5)
    a += path(slant(x-103, 405, 206, 68), NAVY, ink, 5)
    a += txt(x, 453, ('มิน', 'GitHub', 'ก้อง')[repo], 40, 1, base)
    if repo == 1:
        a += use('paw', x-103, 409, .72, -13) + use('paw', x+95, 406, .72, 16)
    return panel(x-246, x+246, a, 'repo-'+str(repo), WHITE)


def delivery(key, x, y, command, numbers, delay, left=False):
    # Wide arrows denote transfers. Green edges in the three histories stay local.
    height = 48 if '\n' in command else 35
    shape = f'M-171 {-height}H130V{-height-17}L174 0L130 {height+17}V{height}H-171Z'
    a = group(path(shape, ink), 5, 6, rot=180 if left else 0)
    a += group(path(shape, '#beefdf', ink, 5), rot=180 if left else 0)
    start = -134 if not left else 134
    for i, n in enumerate(numbers):
        pos = start + (60*i if not left else -60*i)
        a += circle(pos, 0, 26, MAIN, WHITE, 3) + code(pos, 9, str(n), 26, WHITE)
    rows = command.splitlines()
    for i, line in enumerate(rows):
        a += code((-1 if left else 1)*(10+34*(len(numbers)-1)),
                  11+36*i-18*(len(rows)-1), line, 32)
    return part(key, group(a, x, y), delay, 'reveal')


def repository(repo, step):
    x = CENTRES[repo]
    tip = TIPS[step-1][repo]
    commits = [Commit(f'{n}@lab', x-146+96*(n-13), 614, 32, 20) for n in range(13, tip+1)]
    last = commits[-1]
    head = None if repo == 1 else Head('main', x+(66 if tip == 13 else -136), 527, 130, 54, 32)
    branch = Branch('main', last.name, last.x, 527, 118, 48, 27)
    prefix = 'copy-'+str(repo)
    # A transferred node starts at the matching node in the source repository.
    # The drawing is outside the portrait clip so the whole trip stays visible.
    a = ''
    edges = ''
    for n in range(13, 17):
        key = f'{prefix}-{n}'
        source, delay = TRANSFERS.get((repo, n), (None, 0))
        if n > tip:
            if source is not None:
                a += part(key, group('', extra=f'data-x="{CENTRES[source]}" data-y="0"'), effect='move')
            continue
        item = commits[n-13]
        halo, body = node(item)
        if n > 13:
            edge = connect(commits[n-14], item, MAIN)
            edges += part(key+'-edge', edge, delay+(110 if source is not None else 0))
        effect = 'move' if source is not None else 'appear'
        if n == 13:
            delay, effect = 190*repo, 'reveal'
        a += part(key, group(halo+body, extra=f'data-x="{x}" data-y="0"'), delay, effect)
    a += edges
    active = head is not None
    ref = tag(branch, active) + connect(branch, last, EDGE if active else MAIN, active)
    a += part(prefix+'-branch', group(ref, extra=f'data-branch="main" data-target="{last.name}"'))
    if active:
        meta = f'data-head="main" data-x="{head.x}" data-y="{head.y}"'
        a += part(prefix+'-head', group(badge(head), extra=meta), effect='move')
        a += part(prefix+'-pointer', connect(head, branch, HEAD, pointing_at_active=True), 120)
    return f'<g data-graph="{prefix}">{a}</g>\n'


def render(step):
    o = lab_header(TITLE, int(__name__[-2:]), 3, GUIDE, step, 56)
    for repo in range(3):
        o += portrait(repo, step)
    for repo in (0, 2, 1):
        o += repository(repo, step)
    if step == 1:
        o += delivery('publish', 495, 310, 'git push -u\norigin main', [13], 60)
        o += delivery('clone', 1105, 310, 'git clone', [13], 265)
    elif step == 2:
        o += delivery('publish-two', 495, 310, 'git push', [14, 15], 35)
    else:
        o += delivery('pull-two', 1105, 246, 'git pull', [14, 15], 0)
        o += delivery('push-one', 1109, 358, 'git push', [16], 360, True)
    return o + takeaway(CAPTIONS[step-1], 1350, 36, .80, step == 3, 420)
