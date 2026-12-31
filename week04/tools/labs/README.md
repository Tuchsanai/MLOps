# รัน LAB ของ Week 04 จริง แล้วสร้างคู่มือกับ GIF

ต้นฉบับอยู่ที่ `src/lab1.md` ถึง `src/lab4.md` แก้ที่นั่นแล้วรันใหม่ อย่าแก้ `README.md` ของแต่ละ LAB ตรง ๆ เพราะจะถูกเขียนทับ

```bash
python week04/tools/labs/run.py 1 2 3 4
```

ต้องมี Docker, `pip install pyte pillow` และรันบน Windows ใช้เวลาราว 1 นาที สคริปต์เปิด container ทดลองหนึ่งตัว ล็อกอินด้วย SSH พิมพ์ทุกคำสั่งตามลำดับ แล้วลบ container เอง ใช้ส่วน SSH และตัววาด GIF จาก `week03/tools/labs/run_lab.py`

| ในต้นฉบับ | สคริปต์ทำอะไร |
|---|---|
| `**ก. ชื่อช่วง**` แล้วบล็อก `bash` | พิมพ์จริง ใส่ GIF และผลรันไว้ใต้บล็อก |
| `{{ข้อความ commit}}` | แทนด้วยรหัสของ commit นั้น |
| `<!-- key Ctrl+X -->` | กดปุ่มในหน้าจอ nano ที่คำสั่งก่อนหน้าเปิดไว้ |
| `<!-- github -->` | ขั้นที่คุยกับ GitHub ถ้าไม่ใส่ `--github` จะซ้อมกับ repository จำลอง และคงผลที่เคยบันทึกจาก GitHub จริงไว้ |
| `<!-- starter -->` | ขั้นดาวน์โหลดโปรเจกต์ตั้งต้น ใช้ได้จริงหลัง push `starter/digit-lab.tar.gz` ขึ้น GitHub |

รันขั้น GitHub จริงด้วย `--github ไฟล์.env` ในไฟล์ต้องมี `GIT_USER_NAME` และ `GIT_TOKEN` และต้องสร้าง private repository ว่างชื่อ `digit-lab` ไว้ก่อนทุกครั้ง ชื่อบัญชีจริงถูกแทนด้วย `OWNER` ในคู่มือและ GIF

`--check` รันเทียบอย่างเดียวโดยไม่เขียนไฟล์ ส่วนโปรเจกต์ตั้งต้นสร้างจาก `week04/starter/make_digit_lab.sh`
