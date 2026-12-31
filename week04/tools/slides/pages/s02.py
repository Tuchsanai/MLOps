from art import *
from sources import DIGITS

TITLE = 'กรณีศึกษา: ระบบอ่านรหัสไปรษณีย์จากลายมือ'
QUESTION = 'จะระบุ commit ที่เป็นสาเหตุได้อย่างไร'
ANSWER = 'ย้าย HEAD ไปยัง commit ก่อนหน้าทีละรายการแล้วทดสอบซ้ำ ซึ่งจะปฏิบัติใน LAB 3'
STEPS = 2
CAPTIONS = ['หาก commit หนึ่งรายการมีข้อผิดพลาด ผลการทำนายจะเปลี่ยนไปอย่างไร',
            'ข้อผิดพลาดใน commit เดียวทำให้พื้นที่ปลายทางเปลี่ยนไป']


def envelope():
    a=rect(-137,-78,274,156,base,ink,7,7)
    a+=path('M-135 75L-20 -18H20L135 75',stroke=ink,w=5)
    a+=path('M-133 -75L-10 12Q0 19 10 12L133 -75Z',light,ink,6)
    a+=circle(0,7,23,hot,ink,5)+circle(0,7,10,ink)
    return a


def postmark():
    # A paw print and a cancellation mark on the letter
    a=''.join(path(f'M-217 {y}c48 -32 87 32 135 0h26',stroke=NAVY,w=4) for y in [-19,0,19])
    a+=circle(0,0,53,base,NAVY,4)+circle(0,0,45,base,NAVY,2.5)
    a+=path('M-25 15Q-22 3 -10 -4Q0 -11 10 -4Q25 5 25 15Q24 28 12 23Q0 20 -10 23Q-26 27 -25 15',NAVY)
    for x,y in [(-27,-6),(-10,-21),(10,-21),(27,-6)]:
        a+=circle(x,y,7,NAVY)
    return group(a,873,271,.86,-9)


def letter(changed):
    frame='M68 179H1001L974 694H41Z'
    a=''
    for k in range(20):
        for y in (179,677):
            a+=path(slant(38+k*50,y,36,17,11),hot if k%2 else NAVY)
    a+=txt(111,282,'รหัสไปรษณีย์จากลายมือ',40,1,anchor='start')
    a+=postmark()
    predicted='10530' if changed else '10520'
    xs=[170+176*i for i in range(5)]
    for i,(x,digit) in enumerate(zip(xs,DIGITS)):
        a+=rect(x-78,332,156,156,WHITE,ink,3.5,6)
        for j,shade in enumerate(digit['pixels']):
            if shade:
                a+=rect(x-72+(j%8)*18,338+(j//8)*18,18,18,ink,extra=f'opacity="{shade/16}"')
    a+=txt(521,545,'ผลการทำนาย',33,1,NAVY)
    a+=path('M108 533H374M666 533H926',stroke=NAVY,w=3)
    if changed:
        a+=part('fourth-highlight',rect(xs[3]-56,556,112,101,hilite,ink,4,12))
    a+=f'<g aria-label="{predicted}">'
    for i,x in enumerate(xs):
        a+=part('digit'+str(i),code(x,635,predicted[i],82),0,'pop')
    return boxdraw(frame,a+'</g>','letter',base)


def destination(changed):
    panel='M1030 179H1557L1530 694H1003Z'
    a=rayburst(1290,394,346,270,18,base,seed=15)+speed(1290,376,190,592,44)
    a+=cat(1290,326,.96,-5,'shock' if changed else 'idea',key='postcat')
    a+=exclaim(1469,265,.6,19,base) if changed else sparkle(1456,259,38,base,-6)
    a+=group(envelope()+use('paw',-121,0,.86,-68)+use('paw',118,0,.86,58),1282,502,.96,-5)
    a+=rect(993,548,581,154,WHITE,ink,5)
    a+=path('M1001 616H1555V707H1001Z',NAVY)
    pin=path('M0 22Q-34 -16 0 -22Q34 -16 0 22Z',hot,ink,4)+circle(0,-5,6,base,ink,3)
    a+=group(pin,1111,583,1.04)
    a+=part('destination',txt(1300,596,'Nong Chok' if changed else 'Lat Krabang',40,1),120)
    a+=part('test',code(1270,666,'Wrong: 56 of 540 digits' if changed else 'Wrong: 6 of 540 digits',31,base),220)
    return boxdraw(panel,a,'address',hot)


def render(step):
    o=header(TITLE,2,1196,58,f'{step}/{STEPS}')
    return o+letter(step==2)+destination(step==2)+takeaway(CAPTIONS[step-1],1370,35,question=step==1)
