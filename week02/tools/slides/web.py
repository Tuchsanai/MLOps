"""GitHub walkthroughs. Each pair uses the matching p<page>-<beat> GIF and lens."""
import kit as k


def add():
    k.web(20, 'สร้าง repo ส่วนตัวบน GitHub', 1, [
        ('กด **+** แล้วเลือก **New repository**',
         'ขึ้นหน้า Create a new repository'),
        ('พิมพ์ชื่อ `complaint-urgency`',
         'ขึ้น **is available** สีเขียว\nแปลว่าใช้ชื่อนี้ได้'),
        ('กด Public\nแล้วเปลี่ยนเป็น **Private**',
         'เห็นรูปกุญแจข้างคำว่า Private'),
        ('เปิด **Add README**',
         'สวิตช์เป็น **On**\nจะได้มีรุ่นแรกไว้โคลน'),
        ('กด **Create repository**',
         'เห็นป้าย **Private** และไฟล์ `README.md`'),
    ])
    k.web(21, 'คัดลอกที่อยู่ของ repo', 2, [
        ('กดปุ่ม **Code**',
         'อยู่ที่แท็บ **HTTPS**'),
        ('กดปุ่มคัดลอก',
         'ขึ้นเครื่องหมายถูก `OWNER` คือชื่อบัญชีของคุณ'),
    ])
    k.web(23, 'ไปหน้าสร้าง PAT', 3, [
        ('กดรูปโปรไฟล์\nแล้วเลือก **Settings**',
         'ขึ้นหน้า Settings ของบัญชี'),
        ('เลื่อนลงล่าง แล้วกด **Developer settings**',
         'เมนูซ้ายเหลือ 3 รายการ'),
        ('กด **Personal access tokens** แล้วเลือก **Tokens (classic)**',
         'หัวข้อขึ้นว่า Personal access tokens (classic)'),
        ('กด **Generate new token** แล้วเลือกบรรทัดที่มี **(classic)**',
         'ถ้า GitHub ให้ยืนยันตัวตน\nให้ทำก่อน แล้วจะขึ้นหน้า\nNew personal access token'),
    ])
    k.web(24, 'ตั้งค่า PAT แล้วกดสร้าง', 3, [
        ('ช่อง **Note** พิมพ์ `devtools-mlops`',
         'ชื่อนี้ไว้เตือนว่าใช้รหัสที่ไหน'),
        ('เลือกอายุ **30 days**',
         'ปุ่มขึ้นวันหมดอายุ'),
        ('ติ๊กช่อง **repo** ช่องบนสุด',
         'ช่องย่อยข้างใต้ถูกเลือกให้เอง'),
        ('**หยุดแชร์จอก่อน** แล้วกด **Generate token**',
         'คัดลอกรหัสที่ขึ้นต้นด้วย `ghp_` เก็บไว้ทันที GitHub แสดงครั้งเดียว'),
    ])
    k.web(30, 'สร้าง repo ว่างรอไว้', 1, [
        ('กด **+** เลือก **New repository** แล้วตั้งชื่อ `iris-remote-lab`',
         'ขึ้น **is available** ในภาพใช้บัญชีตัวอย่าง `ml-student`'),
        ('เปลี่ยนเป็น **Private**',
         'เห็นรูปกุญแจข้างคำว่า Private'),
        ('ปล่อย **Add README** เป็น **Off** แล้วกด **Create repository**',
         'ต้องว่าง เพราะทุกรุ่นจะมาจากเครื่องเรา'),
        ('เลือก **HTTPS** แล้วกดคัดลอก',
         'เก็บที่อยู่นี้ไว้ใช้ตอนเชื่อมเครื่องกับ GitHub'),
    ])
    k.web(41, 'สร้าง repo ว่างชื่อ Iris-demo', 2, [
        ('กด **+** เลือก **New repository** แล้วพิมพ์ชื่อ `Iris-demo`',
         'ขึ้น **is available** สีเขียว'),
        ('เปลี่ยนเป็น **Private**',
         'เห็นรูปกุญแจข้างคำว่า Private'),
        ('ปล่อย **Add README** เป็น **Off** แล้วกด **Create repository**',
         'ปิดไว้ เพราะไฟล์ของเรามี `README.md` อยู่แล้ว'),
    ])
    k.web(42, 'อัปโหลด 3 ไฟล์ขึ้นเป็น v1', '2–3', [
        ('กด **uploading an existing file**',
         'ขึ้นหน้า **Drag files here** ให้วางไฟล์'),
        ('กด **choose your files**\nแล้วเปิดโฟลเดอร์\n`iris-starter`',
         'เห็น 3 ไฟล์ที่แตกจาก zip ไว้ในขั้นที่ 1'),
        ('กด **Ctrl** ค้างไว้ คลิกให้ครบ **3 ไฟล์** แล้วกด **Open**',
         'ชื่อไฟล์ต้องไม่มี `iris-starter/` นำหน้า'),
        ('กด **Commit changes**',
         'เห็น 3 ไฟล์ และ **1 Commit** นี่คือ v1'),
        ('กด **Code** แล้ว\nคัดลอกที่อยู่ **HTTPS**',
         'มินกับพลอยใช้ที่อยู่เดียวกัน'),
    ])
