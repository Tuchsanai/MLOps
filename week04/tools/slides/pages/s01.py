from art import *

TITLE = 'Undoing Changes และ Versioning ใน Git'
QUESTION = 'หากส่ง commit ที่ผิดพลาดให้ผู้ร่วมงานแล้ว สามารถลบทิ้งได้ทันทีหรือไม่'
ANSWER = 'ขึ้นอยู่กับสถานะของการเปลี่ยนแปลง บทนี้อธิบายหลักการเลือกคำสั่งตามสถานะนั้น'
HINT_ABOUT = 'บทนี้ศึกษาการแก้ไขข้อผิดพลาดใน Git ครอบคลุมระดับไฟล์ ระดับ commit และระดับ version ที่ส่งมอบแล้ว'
HINT_STEPS = [
    'เลื่อนทีละขั้นด้วยแป้นลูกศรขวา คำอธิบายส่วนนี้ปรากฏได้ทุกหน้า และเปิดหรือปิดด้วยปุ่ม Hint หรือแป้น `H`',
]
STEPS = 1

def render(step):
    o=rect(0,0,1600,900,accent)
    o+=path('M1058 0H1600V900H652Z','url(#dot)',extra='opacity=".53"')
    o+=path('M0 662L758 517L497 713H0Z','url(#dot)',extra='opacity=".40"')
    o+=rayburst(1260,394,606,562,23,base,seed=37,inner=.59,rot=-.08)
    o+=speed(1250,369,347,1140,78,ink,221,407,width=1.55)
    o+=path('M-10 697L1612 632V910H-10Z',base,ink,7)
    o+='<ellipse cx="1224" cy="794" rx="346" ry="32" fill="'+ink+'"/>'
    o+=path('M1327 751C1574 768 1622 621 1532 569C1470 535 1443 603 1490 625',stroke=FUR,w=53)
    o+=path('M1523 567Q1489 548 1473 577',stroke=art,w=39)
    o+=clip('hero','M800 0H1602V778H800Z',cat(1237,339,1.86,5,'inspect'))
    o+=use('laptop',1112,669,1.79,-2)
    o+=use('paw',1376,720,1.74,11)
    o+=exclaim(1533,101,.9,21,hot)+sparkle(959,150,41,hot,-12)+sparkle(918,210,19,base,10)
    o+=sparkle(1519,328,43,hot,8)+sparkle(1558,384,20,ink,-9)
    o+=path('M933 406l-13 -16M932 425l-32 -5M939 446l-22 14',stroke=ink,w=8)
    # Course and two-line hand-lettered title
    o+=path(slant(36,49,800,70,20),NAVY)
    o+=txt(436,96,'06048208 MLOps · Week 04 (Git สัปดาห์ที่ 3 จาก 3)',29,0,base,maxw=770)
    title=''
    for x,y,fs,t in [(0,0,93,'Undoing Changes'),(-8,132,77,'และ Versioning ใน Git')]:
        title+=txt(x+5,y+12,t,fs,1,ink,'start',ink,18)
        title+=txt(x,y,t,fs,1,ink,'start',base,16)
    o+=group(title,58,313,1,-4.8)
    o+=path('M96 507H728Q784 506 836 474L801 521Q841 539 827 582Q815 640 768 640H98C8 640 8 507 96 507Z',base,ink,6)
    o+=txt(429,562,'การกู้คืนไฟล์ การย้อน commit',36)
    o+=txt(429,610,'และการกำหนด version อย่างเป็นระบบ',36)
    o+=path('M49 737V854',stroke=TEAL,w=9)
    o+=txt(77,757,'ผศ. ดร.ทัศนัย พลอยสุวรรณ',34,1,anchor='start')
    o+=txt(77,805,'คณะเทคโนโลยีสารสนเทศ',28,anchor='start')
    o+=txt(77,851,'สถาบันเทคโนโลยีพระจอมเกล้าเจ้าคุณทหารลาดกระบัง (KMITL)',28,anchor='start')
    return o
