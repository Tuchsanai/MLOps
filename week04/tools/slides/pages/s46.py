from art import *
from lab import divider
from lab4 import STABLE, PATCH
from people import person
from release import GOLD, label

TITLE = 'LAB 4: การกำหนด version ด้วย git tag'
QUESTION = 'LAB นี้ใช้คำสั่งย้าย HEAD ใดจากช่วงต้นบท'
ANSWER = 'git stash, git switch --detach และ git switch -c'
HINT_ABOUT = 'แนะนำ LAB 4 ซึ่งฝึกกำหนด version และแก้ไข version ที่ส่งมอบแล้ว'
HINT_STEPS = [
    'ภาพแสดงลำดับของงาน คือส่งมอบ `v1.0` จากนั้นแก้ไขข้อผิดพลาดและกำหนดเป็น `v1.0.1`',
]
STEPS = 1
SECTION = 'LAB 4'  # starts here


def parcel():
    # Wrap a parcel in the same pink ribbon as the little gift on page 23.
    a = path('M407 363L464 301H761L718 363Z', '#fff1d5', ink, 6)
    a += path('M718 363L761 301V566H718Z', '#e29c58', ink, 6)
    a += rect(407, 363, 311, 202, '#ffdd9e', ink, 6)
    a += path('M407 365H718V400H407Z', '#fff1d5', ink, 5)
    a += path('M718 365L761 301V337L718 400Z', '#edb169', ink, 5)
    a += path('M454 566V363L506 301H566L515 363V566Z', hot, ink, 5)
    a += path('M455 363H514M470 385V541', stroke=light, w=5)
    # Loops and loose ends meet at the knot on top of the box.
    a += path('M513 331Q476 358 451 374L453 355L433 351Q473 343 504 326'
              'M513 331Q546 366 586 371L578 348L592 342Q555 341 522 325', hot, ink, 5)
    a += path('M507 333C476 335 440 308 453 282Q478 258 511 322'
              'M518 329C535 275 594 257 594 295Q591 333 518 329Z', hot, ink, 6)
    a += path('M472 302Q491 313 505 328M524 327Q547 305 573 303', stroke=ink, w=5)
    a += rect(496, 311, 36, 36, hot, ink, 5, 12)
    a += label(STABLE, 611, 468, w=252, h=98, fs=58, angle=8)
    cord = 'M511 331Q454 418 520 455'
    a += path(cord, stroke=ink, w=10) + path(cord, stroke=GOLD, w=4)
    return a


def tying():
    # Min's cuff and fingers overlap the ribbon, leaving the tag unobstructed.
    a = path('M274 465Q303 439 330 463L345 473L391 398L445 437'
             'Q389 577 327 553Q289 540 275 502', TEAL, ink, 7)
    a += path('M291 499Q341 554 380 502L432 431L440 436Q391 562 337 552Q299 544 291 499Z',
              '#08716f')
    a += path('M345 473L330 496M342 480L328 475', stroke=ink, w=5)
    a += path('M393 411L407 385C404 359 414 341 438 332L467 318'
              'Q491 310 486 330L457 350Q481 344 483 359Q495 371 484 382'
              'Q489 393 477 402Q476 414 454 416L434 440Z', '#ffd7b1', ink, 6)
    a += path('M457 350L439 364M483 359L460 372Q448 378 453 387L460 393'
              'M484 382L465 389Q455 399 477 402M438 364Q455 374 434 390', stroke=ink, w=4)
    a += path('M377 412L393 390L453 431L438 456Z', '#16a7a1', ink, 6)
    return a + circle(398, 410, 6, base, ink, 3)


def render(step):
    a = rect(36, 158, 1540, 405, 'url(#dot)', extra='opacity=".38"')
    a += rayburst(1193, 404, 526, 352, 19, base, seed=34, inner=.71)
    a += speed(1207, 406, 292, 655, 54, width=1.4)
    left = 'M20 155H884L774 572H20Z'
    a += path(left, light, ink, 7) + path(left, 'url(#white)')
    a += person('min', 'smile', 230, 345, 1.47, 8) + parcel() + tying()
    a += sparkle(395, 256, 33, GOLD, 8) + sparkle(420, 225, 15, base)
    a += path('M602 260l13 -29M623 275l30 -20M635 292l34 -6', stroke=ink, w=6)
    a += group(path('M-59 -22H3V-53L73 0L3 53V22H-59Z', hot, ink, 7), 827, 358, .88, -8)
    a += cat(1358, 362, 1.02, 8, 'wink')
    a += path('M1268 482Q1225 457 1177 348', stroke=ink, w=55)
    a += label(PATCH, 1045, 405, w=376, h=142, fs=66, angle=-9)
    a += use('paw', 1168, 317, 1.13, 18) + use('paw', 1217, 455, 1.11, -23)
    a += sparkle(991, 264, 45, GOLD, -7) + sparkle(1047, 237, 21, hot, 8)
    a += sparkle(1480, 479, 30, base, 4)
    return divider(TITLE, int(__name__[-2:]), 4, 'กำหนด v1.0 แล้วแก้ไขข้อผิดพลาดใน version ที่ส่งมอบแล้ว',
                   a, fs=65, length=1260)
