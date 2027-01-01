# LAB 4 · ก้องรับรายงานล่าสุด

[← LAB 3](../00_LAB3/README.md) · [LAB 5 →](../02_LAB5/README.md)

## วัตถุประสงค์

มินส่งข้อมูลขึ้น `dev2` แล้ว ก้องจึงทิ้งไฟล์ที่แก้เองเมื่อวันจันทร์ แล้วเริ่มใหม่จากโปรเจกต์ของมิน เป้าหมายคือได้คะแนนเท่ากับ `report-2` ของมิน โดยไม่คัดลอกไฟล์ข้อมูลจากโฟลเดอร์ของมิน

เมื่อจบแล็บ ผู้เรียนจะสามารถ

1. บอกได้ว่า `git clone` ได้อะไรมา และขาดอะไร
2. รับข้อมูลจากที่เก็บส่วนกลางด้วย `dvc pull`
3. ตรวจได้ว่าข้อมูลที่ได้ตรงกับของเพื่อน

## ทฤษฎีที่ใช้ในแล็บนี้

โค้ดกับข้อมูลเดินทางคนละทาง ผู้รับจึงต้องรับสองครั้ง

| | มาจากไหน | คำสั่ง | ได้อะไร |
|---|---|---|---|
| ครั้งที่ 1 | Git | `git clone` | โค้ด ประวัติ ป้ายรุ่น และบัตรรับฝาก |
| ครั้งที่ 2 | `dev2` | `dvc pull` | ตัวข้อมูลที่ตรงกับบัตร |

ในงานจริงก้องจะ clone จาก GitHub แบบ Week 02 บทนี้ clone จากโฟลเดอร์ของมินในเครื่องเดียวกัน เพื่อไม่ต้องเตรียม repository เพิ่ม ผลที่ได้เหมือนกัน

## ภาพรวมของแล็บ

| ส่วน | ทำอะไร | ทำในขั้น |
|---|---|---|
| รับโค้ด | clone แล้วลองรัน | 1 |
| หาที่เก็บข้อมูล | บอก DVC ของก้องว่า `dev2` อยู่ไหน | 2 |
| รับข้อมูล | `dvc pull` แล้วรันอีกครั้ง | 3 |

## เริ่มแล็บ · ล็อกอินเข้า devtools

เปิด **Windows PowerShell** แล้วพิมพ์คำสั่งนี้ (ถ้าหน้าต่าง SSH จาก LAB 3 ยังเปิดอยู่ ใช้ต่อได้เลย)

```powershell
ssh -p 2222 root@localhost
```

ใส่รหัสผ่าน `passwd` เมื่อเห็น `root@devtools` แปลว่าเข้ามาแล้ว คำสั่งต่อจากนี้พิมพ์ใน devtools ทั้งหมด ในแล็บนี้**คุณคือก้อง** ทำงานในโฟลเดอร์ `mail-lab/kong`

## 1. รับโค้ดจากมิน

**ก. clone โปรเจกต์**

```bash
cd /workspace/mail-lab
git clone min kong
cd kong
ls
```

![LAB 4 ขั้น 1ก clone โปรเจกต์](images/lab4-01a.gif)

```text
$ git clone min kong
Cloning into 'kong'...
done.
$ ls
answers.csv.dvc  predictions.csv  score.py
```

ได้ `score.py`, `predictions.csv` และบัตร `answers.csv.dvc` แต่ไม่มี `answers.csv`

**ข. ลองรันทั้งอย่างนั้น**

```bash
python score.py
```

![LAB 4 ขั้น 1ข ลองรันทั้งอย่างนั้น](images/lab4-01b.gif)

```text
$ python score.py
Missing file: answers.csv
```

`Missing file: answers.csv` ก้องมีบัตรรับฝากแล้ว แต่ยังไม่มีของ

## 2. บอก DVC ว่าไปรับที่ไหน

**ก. ลองรับเลย**

```bash
dvc pull
```

![LAB 4 ขั้น 2ก ลองรับเลย](images/lab4-02a.gif)

```text
$ dvc pull
No remote provided and no default remote set.
Everything is up to date.
ERROR: failed to pull data from the cloud - Checkout failed for following targets:
answers.csv
Is your cache up to date?
<https://error.dvc.org/missing-files>
```

`No remote provided` แปลว่า DVC ของก้องยังไม่รู้ว่าที่เก็บส่วนกลางอยู่ไหน เพราะใน LAB 3 มินตั้งที่อยู่ด้วย `--local` ซึ่งไม่ติดมากับ Git

แม้จะเห็น `Everything is up to date.` แต่บรรทัด `ERROR` บอกว่ายังเอา `answers.csv` มาใช้ไม่ได้ ให้อ่านครบทุกบรรทัดเสมอ

**ข. ตั้งที่อยู่เดียวกับมิน**

```bash
dvc remote add --local -d cloud ssh://root@dev2/srv/dvc/run01
```

![LAB 4 ขั้น 2ข ตั้งที่อยู่เดียวกับมิน](images/lab4-02b.gif)

```text
$ dvc remote add --local -d cloud ssh://root@dev2/srv/dvc/run01
Setting 'cloud' as a default remote.
```

ต้องเป็นที่อยู่เดียวกับใน LAB 3 ทุกตัวอักษร ถ้ามินใช้ `run02` ก้องก็ต้องใช้ `run02`

## 3. รับข้อมูล

**ก. ดึงข้อมูลจาก dev2**

ใส่รหัสผ่านของ `dev2` คือ `passwd`

```bash
dvc pull
ls
```

![LAB 4 ขั้น 3ก ดึงข้อมูลจาก dev2](images/lab4-03a.gif)

```text
$ dvc pull
root@dev2's password:
A       answers.csv
1 file fetched and 1 file added
$ ls
answers.csv  answers.csv.dvc  predictions.csv  score.py
```

`A` หน้าชื่อไฟล์แปลว่าเพิ่มไฟล์ใหม่ ตอนนี้มี `answers.csv` แล้ว

**ข. นับคะแนน**

```bash
python score.py
```

![LAB 4 ขั้น 3ข นับคะแนน](images/lab4-03b.gif)

```text
$ python score.py
A  18/20  wrong: M07, M17
B  19/20  wrong: M17
```

ได้ A 18/20, B 19/20 เท่ากับรายงานวันจันทร์ของมิน

**ค. ตรวจว่าเป็นข้อมูลชุดเดียวกับของมินจริง**

```bash
md5sum answers.csv ../min/answers.csv
```

![LAB 4 ขั้น 3ค ตรวจว่าเป็นข้อมูลชุดเดียวกับของมินจริง](images/lab4-03c.gif)

```text
$ md5sum answers.csv ../min/answers.csv
33c3fbf0db9e84a41ff152d0f47a1eb8  answers.csv
33c3fbf0db9e84a41ff152d0f47a1eb8  ../min/answers.csv
```

**ตรวจผล** รหัสตรงกันทุกตัวอักษร ก้องได้ข้อมูลชุดเดียวกับมิน โดยรับมาจาก `dev2` ไม่ได้คัดลอกจากโฟลเดอร์ของมิน

## สรุป

- `git clone` ได้โค้ดกับบัตร · `dvc pull` ได้ตัวข้อมูล
- ผู้รับต้องรู้ที่อยู่ของที่เก็บส่วนกลาง และต้องมีสิทธิ์ล็อกอินเข้าไป
- ลำดับของผู้รับคือ **รับโค้ดก่อน แล้วค่อย `dvc pull`**

ก้องกำลังจะปิดเครื่อง หัวหน้าก็เดินมาบอกว่า “ขอดูรายงาน**วันศุกร์**ด้วย”

[LAB 5 · หัวหน้าขอรายงานวันศุกร์ →](../02_LAB5/README.md)
