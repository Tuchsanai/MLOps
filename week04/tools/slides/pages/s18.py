from art import *
from divider import subject
from graph import Branch, Commit, Head, graph, line
from people import person
from sources import output

TITLE = 'การเปรียบเทียบ git reset กับ git revert'
QUESTION = 'หากบังคับด้วย git push --force จะเกิดผลอย่างไร'
ANSWER = 'commit 8 และ 9 จะหายจาก main ใน GitHub และ history ของก้องจะไม่ตรงกับทีม'
HINT_ABOUT = 'เปรียบเทียบผลของ `git reset` และ `git revert` เมื่อ commit อยู่ใน repository ของผู้ร่วมงานแล้ว'
HINT_STEPS = [
    'เมื่อทีมรับ commit ไปแล้ว การถอย `main` ในเครื่องจะทำให้ history ต่างจากของทีม',
    'หลัง push และ pull แล้ว ทั้งสาม repository มี commit เหมือนกัน การเปลี่ยน history ในเครื่องเดียวจึงกระทบผู้อื่น',
    '`main` ของมินชี้ commit 7 งานใน commit 9 จึงหายไปด้วย แต่ GitHub และก้องยังมีครบ ข้อความ `rejected` คือการปฏิเสธ push',
    '`git reset --hard origin/main` ทำให้มินกลับมาตรงกับ GitHub จากนั้น `git revert` เพิ่ม commit R และก้องรับได้ด้วย `git pull`',
]
CAPTIONS = [
    'ก่อนแก้ไข: มิน GitHub และก้อง มี commit 7, 8 และ 9 ตรงกัน',
    'GitHub ปฏิเสธ เพราะ history ของมินขาด commit 8 และ 9',
    'git revert เพิ่ม commit ต่อจากเดิม จึง push และ pull ได้ตามปกติ',
]
STEPS = 4


def portrait(repo, step):
    a = rect(-263, 158, 526, 131, hot if repo == 'origin' else light)
    a += rect(-263, 158, 526, 131, 'url(#white)', extra='opacity=".68"')
    step = max(step, 0)
    if repo == 'origin':
        a += rayburst(-72, 243, 160, 123, 15, base, seed=7)
        a += cat(-70, 231, .55, -5, ['idea', 'shock', 'wink'][step], key='host')
        a += txt(80, 243, 'GitHub', 39, 1, stroke=base, sw=9)
        if step == 1:
            a += part('denied', exclaim(-152, 213, .46, -14, base))
        if step == 2:
            a += part('accepted', sparkle(-149, 210, 27, '#ffda73', 6))
    else:
        is_min = repo == 'min'
        pose = ['smile', 'shock' if is_min else 'curious', 'smile'][step]
        a += person(repo, pose, -106 if is_min else -23, 225, .68, 5 if is_min else -4, key=repo+'-face')
        a += use('laptop', -31 if is_min else -96, 309, .48, -3)
        a += txt(39 if is_min else 126, 247, 'มิน' if is_min else 'ก้อง', 45, 1, stroke=base, sw=9)
        if step == 2:
            a += part(repo+'-success', sparkle(-190 if is_min else 55, 210, 23, '#ffda73', 8))
    a += rect(-266, 286, 532, 250, WHITE)
    a += path('M-260 286H260', stroke=ink, w=5)
    if repo == 'origin':
        a += use('paw', -132, 284, .54, -18) + use('paw', -7, 284, .55, 13)
    return a


def repository(repo, step):
    frame = 'M-224 165H249L227 515H-246Z'
    a = portrait(repo, step)
    behind = step == 1 and repo == 'min'
    commits = line([-152] if behind else [-152, -47, 58], 429, 29, first=7, fs=20)
    if step == 2:
        commits.append(Commit('R@9', 163, 429, 29, 20, True))
    tip = commits[-1]
    branch = Branch('main', tip.name, tip.x, 343, 116, 45, 26)
    head = None if repo == 'origin' else Head('main', 4 if repo == 'min' and step else -115, 343, 119, 51, 31)
    a += graph(repo, commits, [branch], head)
    if behind:
        # Empty positions on Min's row line up with the missing commits on GitHub.
        for x in (-47, 58):
            a += part('missing'+str(x), circle(x, 429, 28, '#fff5f6', HEAD, 3, 'stroke-dasharray="5 7"')
                      + path(f'M{x-10} 419l20 20m-20 0l20 -20', stroke=HEAD, w=5))
    return boxdraw(frame, a, repo+'-panel', WHITE)


def console(step):
    frame = 'M53 544H1543L1533 699H43Z'
    if step == 0:
        a = part('same', txt(793, 634, 'ทั้งสามแห่งมี history เดียวกัน', 42, 1, '#97f6d2'))
        return boxdraw(frame, a, 'console', ink)
    # Restore Min's local branch before creating R. Kong pulls only after the push.
    cmd = 'git reset --hard f25d8a7' if step == 1 else 'git reset --hard origin/main'
    a = part('reset', band(80, 558, 556, 56, cmd, 30, base, ink))
    a += chevron(657, 586)
    if step == 2:
        a += part('inverse', band(714, 558, 383, 56, 'git revert 7b804db', 31, base, ink)
                  + chevron(1111, 586))
    else:
        a += path('M715 586H1138L1115 565M1138 586L1115 607', stroke=hot, w=6)
    a += band(1167, 558, 218, 56, 'git push', 33, base, ink)
    result = output('case push', 'git push', step)[1]
    a += part('response', code(788, 669, result, 33, '#ffda83' if step == 1 else '#97f6d2',
                              extra='xml:space="preserve"'), 145)
    return boxdraw(frame, a, 'console', ink)


def render(step):
    if step == 1:
        return subject(2, int(__name__[-2:]), 'revert')
    o = header(TITLE, int(__name__[-2:]), 1222, 62, f'{step}/{STEPS}')
    step -= 2
    for x, repo in zip([284, 794, 1304], ['min', 'origin', 'kong']):
        o += group(repository(repo, step), x)
    if step == 1:
        denied = circle(536, 226, 36, HEAD, ink, 5) + path('M522 212l28 28m0 -28l-28 28', stroke=base, w=9)
        o += part('stop', denied, 145, 'pop')
    elif step == 2:
        for x, action in [(517, 'git push'), (1063, 'git pull')]:
            transfer = path('M-94 -28H55V-45L103 0L55 45V28H-94Z', '#b4f6dc', ink, 5)
            transfer += code(-12, 10, action, 30)
            o += part(action.split()[1], group(transfer, x, 224), 100 if action == 'git push' else 285, 'pop')
    return o + console(step) + takeaway(CAPTIONS[step], 1350, 35, .79)
