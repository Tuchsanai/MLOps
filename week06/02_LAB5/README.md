# LAB 5 · หัวหน้าขอรายงานวันศุกร์

[← LAB 4](../01_LAB4/README.md)

## วัตถุประสงค์

> ขอผลของรายงานวันศุกร์จากเครื่องของก้อง ห้ามคัดลอกไฟล์จากโฟลเดอร์ของมิน

ก้องมีป้าย `report-1` ติดมากับ clone แล้ว และใน LAB 3 DVC ก็บอกมินว่า `in sync` งานนี้จึงควรใช้แค่สองคำสั่งแบบที่มินทำใน LAB 2 แล็บนี้จะดูว่าเป็นอย่างนั้นจริงไหม

เมื่อจบแล็บ ผู้เรียนจะสามารถ

1. ตรวจว่าก้องทำรายงานวันศุกร์ซ้ำได้หรือไม่
2. อธิบายผลที่พบด้วยหลักฐานจากทั้งสองเครื่อง
3. ทำให้ก้องส่งรายงานให้หัวหน้าได้สำเร็จ

## ภาพรวมของแล็บ

| ส่วน | ทำอะไร | คุณคือ | ทำในขั้น |
|---|---|---|---|
| ลองย้อน | ย้อนไปวันศุกร์ในเครื่องของก้อง | ก้อง | 1 |
| ตรวจหลักฐาน | ดูว่าแต่ละเครื่องมีอะไร | มิน | 2 |
| ดำเนินการ | ทำตามสิ่งที่พบ | มิน | 3 |
| ตรวจผล | ทำรายงานวันศุกร์ให้หัวหน้า | ก้อง | 4 |

แล็บนี้ให้ลงมือก่อน แล้วค่อยสรุปหลักการท้ายขั้นที่ 3

## เริ่มแล็บ · ล็อกอินเข้า devtools

เปิด **Windows PowerShell** แล้วพิมพ์คำสั่งนี้ (ถ้าหน้าต่าง SSH จาก LAB 4 ยังเปิดอยู่ ใช้ต่อได้เลย)

```powershell
ssh -p 2222 root@localhost
```

ใส่รหัสผ่าน `passwd` เมื่อเห็น `root@devtools` แปลว่าเข้ามาแล้ว คำสั่งต่อจากนี้พิมพ์ใน devtools ทั้งหมด ทุกครั้งที่ขึ้น `root@dev2's password:` ให้ใส่ `passwd`

## 1. ก้องย้อนไปวันศุกร์

**ก. ย้อนแบบที่มินทำใน LAB 2**

ลองทายก่อนว่าจะได้รายงานวันศุกร์ไหม

```bash
cd /workspace/mail-lab/kong
git switch --detach report-1
dvc checkout
```

![LAB 5 ขั้น 1ก ย้อนแบบที่มินทำใน LAB 2](images/lab5-01a.gif)

```text
$ git switch --detach report-1
HEAD is now at da733f9 Friday report
$ dvc checkout
ERROR: Checkout failed for following targets:
answers.csv
Is your cache up to date?
<https://error.dvc.org/missing-files>
```

ไม่สำเร็จ DVC หาข้อมูลที่ตรงกับบัตรของวันศุกร์ในเครื่องของก้องไม่เจอ เพราะก้องเคยรับมาแค่ของวันจันทร์

**ข. ไปรับจาก dev2**

ในเครื่องไม่มีก็ไปรับจากส่วนกลาง

```bash
dvc pull
```

![LAB 5 ขั้น 1ข ไปรับจาก dev2](images/lab5-01b.gif)

```text
$ dvc pull
root@dev2's password:
WARNING: Some of the cache files do not exist neither locally nor on remote. Missing cache files:
md5: b9c17ec8b9a68fa529a4a832abf6d794
Everything is up to date.
ERROR: failed to pull data from the cloud - Checkout failed for following targets:
answers.csv
Is your cache up to date?
<https://error.dvc.org/missing-files>
```

ยังไม่สำเร็จ ข้อความ `do not exist neither locally nor on remote` แปลว่า**ไม่มีทั้งในเครื่องนี้และบน `dev2`**

**ค. ดูว่าข้อมูลที่หายคือชุดไหน**

```bash
grep md5 answers.csv.dvc
ls
```

![LAB 5 ขั้น 1ค ดูว่าข้อมูลที่หายคือชุดไหน](images/lab5-01c.gif)

```text
$ grep md5 answers.csv.dvc
- md5: b9c17ec8b9a68fa529a4a832abf6d794
  hash: md5
$ ls
answers.csv.dvc  predictions.csv  score.py
```

รหัสที่ DVC บอกว่าหายตรงกับบัตรของวันศุกร์ และตอนนี้ไม่มี `answers.csv` ในโฟลเดอร์ ไม่ต้องตกใจ ของวันจันทร์ยังอยู่ในห้องเก็บของของก้อง

## 2. มินช่วยสืบ

ตอนนี้**คุณคือมิน** มีที่ที่ข้อมูลอาจอยู่ได้สองแห่ง คือ `dev2` กับเครื่องของมิน

**ก. บน dev2 มีอะไร**

```bash
cd /workspace/mail-lab/min
ssh dev2 find /srv/dvc/run01 -type f
```

![LAB 5 ขั้น 2ก บน dev2 มีอะไร](images/lab5-02a.gif)

```text
$ ssh dev2 find /srv/dvc/run01 -type f
root@dev2's password:
/srv/dvc/run01/files/md5/33/c3fbf0db9e84a41ff152d0f47a1eb8
```

มีไฟล์เดียว คือของวันจันทร์ ย้อนกลับไปดู LAB 3 ขั้น 3ข ก็มีไฟล์เดียวเหมือนกัน

**ข. ในเครื่องของมินมีอะไร**

```bash
find .dvc/cache -type f
```

![LAB 5 ขั้น 2ข ในเครื่องของมินมีอะไร](images/lab5-02b.gif)

```text
$ find .dvc/cache -type f
.dvc/cache/files/md5/33/c3fbf0db9e84a41ff152d0f47a1eb8
.dvc/cache/files/md5/b9/c17ec8b9a68fa529a4a832abf6d794
```

มีครบสองไฟล์ ข้อมูลวันศุกร์จึงยังอยู่กับมิน แต่**ไม่เคยถูกส่งขึ้นไป**

**ค. แล้วทำไม DVC บอกว่า in sync**

```bash
dvc status -c
dvc status -c --all-tags
```

![LAB 5 ขั้น 2ค แล้วทำไม DVC บอกว่า in sync](images/lab5-02c.gif)

```text
$ dvc status -c
root@dev2's password:
Cache and remote 'cloud' are in sync.
$ dvc status -c --all-tags
root@dev2's password:
	new:                answers.csv
```

คำสั่งแรกตรวจเฉพาะรุ่นที่เปิดอยู่ตอนนี้ จึงตอบว่า `in sync` เมื่อเพิ่ม `--all-tags` ให้ตรวจทุกรุ่นที่ติดป้ายไว้ จึงเห็นว่ามีข้อมูลที่ยังไม่ได้ส่ง (`new`)

## 3. มินส่งให้ครบทุกรุ่น

**ก. ส่งข้อมูลของทุกป้าย**

```bash
dvc push --all-tags
```

![LAB 5 ขั้น 3ก ส่งข้อมูลของทุกป้าย](images/lab5-03a.gif)

```text
$ dvc push --all-tags
root@dev2's password:
1 file pushed
```

`1 file pushed` DVC ส่งเฉพาะรุ่นที่ยังขาด

**ข. ตรวจบน dev2 อีกครั้ง**

```bash
ssh dev2 find /srv/dvc/run01 -type f
```

![LAB 5 ขั้น 3ข ตรวจบน dev2 อีกครั้ง](images/lab5-03b.gif)

```text
$ ssh dev2 find /srv/dvc/run01 -type f
root@dev2's password:
/srv/dvc/run01/files/md5/33/c3fbf0db9e84a41ff152d0f47a1eb8
/srv/dvc/run01/files/md5/b9/c17ec8b9a68fa529a4a832abf6d794
```

ครบสองไฟล์แล้ว

| คำสั่ง | ส่งหรือตรวจข้อมูลของรุ่นไหน |
|---|---|
| `dvc push` · `dvc status -c` | เฉพาะรุ่นที่เปิดอยู่ตอนนี้ |
| `dvc push --all-tags` · `dvc status -c --all-tags` | รุ่นที่เปิดอยู่ และทุกรุ่นที่ติดป้ายไว้ |

## 4. ก้องทำรายงานวันศุกร์

**ก. รับข้อมูลอีกครั้ง**

กลับมาเป็น**ก้อง** ซึ่งยังอยู่ที่ `report-1`

```bash
cd /workspace/mail-lab/kong
dvc pull
python score.py
```

![LAB 5 ขั้น 4ก รับข้อมูลอีกครั้ง](images/lab5-04a.gif)

```text
$ dvc pull
root@dev2's password:
A       answers.csv
1 file fetched and 1 file added
$ python score.py
A  19/20  wrong: M17
B  18/20  wrong: M07, M17
```

ได้ A 19/20, B 18/20 ตรงกับรายงานวันศุกร์ของมิน ส่งให้หัวหน้าได้แล้ว

**ข. กลับมารุ่นปัจจุบัน**

```bash
git switch main
dvc checkout
python score.py
```

![LAB 5 ขั้น 4ข กลับมารุ่นปัจจุบัน](images/lab5-04b.gif)

```text
$ git switch main
Previous HEAD position was da733f9 Friday report
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
$ dvc checkout
M       answers.csv
$ python score.py
A  18/20  wrong: M07, M17
B  19/20  wrong: M17
```

**ตรวจผล** ได้ A 18/20, B 19/20 คราวนี้ `dvc checkout` ใช้ได้ทันทีโดยไม่ต้องต่อ `dev2` เพราะห้องเก็บของของก้องมีครบทั้งสองรุ่นแล้ว

## สรุป

- `dvc push` ส่งเฉพาะข้อมูลของรุ่นที่เปิดอยู่ เมื่อต้องการส่งข้อมูลของทุกป้ายในครั้งเดียว ให้ใช้ `dvc push --all-tags`
- `in sync` แปลว่าครบ**สำหรับรุ่นที่ตรวจ** ไม่ได้แปลว่าครบทุกรุ่น
- หาของไม่เจอ ให้ไล่ดูสามที่ คือในเครื่องเรา บน `dev2` และในเครื่องของคนที่สร้างข้อมูล

กลับไปดูคำทายที่เขียนไว้ท้าย LAB 2 ตอนนั้นคุณตอบว่าอะไร

<a id="auditor"></a>

## งานส่งท้ายบท · ผู้ตรวจสอบคนใหม่

บริษัทส่งผู้ตรวจสอบที่ไม่เคยเห็นโปรเจกต์นี้มาก่อน **คุณคือผู้ตรวจสอบ** ทำงานในโฟลเดอร์ใหม่ชื่อ `mail-lab/auditor` แล้วทำรายงานให้ได้ทั้งสองฉบับ **เริ่มจากวันศุกร์ก่อน แล้วจึงทำวันจันทร์**

กติกา

- เริ่มจาก `git clone` ใหม่ ห้ามคัดลอก `answers.csv` จากโฟลเดอร์ `min` หรือ `kong`
- ใช้เฉพาะคำสั่งที่เรียนมาแล้ว ไม่มีคำสั่งใหม่

ส่งตารางนี้พร้อมภาพหน้าจอตอนรัน `python score.py` ของแต่ละฉบับ

| ป้าย | รหัส `md5` 8 ตัวแรก | เฉลยของ M07 | A ถูก | B ถูก |
|---|---|---|---|---|
| `report-1` | | | | |
| `report-2` | | | | |

แล้วตอบสามข้อนี้ด้วยคำพูดของตัวเอง

1. ทำไม B ได้คะแนนเพิ่ม ทั้งที่คำทำนายเหมือนเดิมทุกซอง
2. ทำไม DVC เคยบอกมินว่า `in sync` แต่ก้องยังทำรายงานวันศุกร์ไม่ได้
3. ก้องกลับมาวันจันทร์ด้วย `dvc checkout` ได้เลย แต่ผู้ตรวจสอบที่เพิ่งรับเฉพาะวันศุกร์ทำแบบนั้นไม่ได้ เพราะอะไร
