# LAB 9 · ผู้ตรวจสอบคนใหม่

[← LAB 8](../03_LAB8/README.md) · [Week 06](../README.md)

## วัตถุประสงค์

ผู้ตรวจสอบที่ไม่เคยเห็นโปรเจกต์นี้ต้องการพิสูจน์ว่า รายงานของ `model-a` และ `model-b` มาจากโมเดลสองตัวนั้นจริง โดย**ห้ามฝึกใหม่** แล็บนี้ไม่มีคำสั่งใหม่ ใช้ทุกอย่างที่เรียนมา

เมื่อจบแล็บ ผู้เรียนจะสามารถ

1. กู้โมเดลทั้งสองรุ่นจาก clone ใหม่
2. บอกได้ว่าเมื่อไรรายงานกับไฟล์โมเดลเป็นคนละรุ่น และแก้ได้
3. แสดงหลักฐานว่าได้ไฟล์ตรงรุ่นโดยไม่ได้สร้างขึ้นใหม่

## เริ่มแล็บ · ล็อกอินเข้า devtools

```powershell
ssh -p 2222 root@localhost
```

ใส่รหัสผ่าน `passwd` ในแล็บนี้**คุณคือผู้ตรวจสอบ** ห้ามใช้ `dvc repro` และห้ามคัดลอกไฟล์จากโฟลเดอร์อื่น

## 1. รับรุ่นล่าสุด

**ก. รับโค้ดและข้อมูล**

```bash
cd /workspace/digit8-lab
git clone -q dev2:/srv/git/digit8.git auditor
cd auditor
git tag
dvc pull
```

![LAB 9 ขั้น 1ก รับโค้ดและข้อมูล](images/lab9-01a.gif)

```text
$ git clone -q dev2:/srv/git/digit8.git auditor
$ git tag
data-v1
data-v2
model-a
model-b
$ dvc pull
A       model.joblib
A       raw.csv
A       test.csv
A       train.csv
4 files fetched and 4 files added
```

ได้ 4 ไฟล์ คือข้อมูลต้นทาง ชุดฝึก ชุดทดสอบ และโมเดล

**ข. ตรวจ model-b**

```bash
python audit.py
dvc status
```

![LAB 9 ขั้น 1ข ตรวจ model-b](images/lab9-01b.gif)

```text
$ python audit.py
report says : 355/360 correct, digit 8: 32/35
this model  : 355/360 correct, digit 8: 32/35
same scores : YES
good enough : YES
$ dvc status
Data and pipelines are up to date.
```

คะแนนตรงกับรายงาน ผ่านเกณฑ์ และ DVC ยืนยันว่าไฟล์ทุกตัวตรงกับที่บันทึกไว้ `model-b` ผ่านการตรวจ

## 2. ย้อนไปตรวจ model-a

**ก. ย้อนด้วย Git**

ลองทายก่อนว่าคะแนนที่วัดได้จะเป็นของรุ่นไหน

```bash
git switch --detach model-a
python audit.py
```

![LAB 9 ขั้น 2ก ย้อนด้วย Git](images/lab9-02a.gif)

```text
$ git switch --detach model-a
HEAD is now at 5ef81f5 Model A
$ python audit.py
report says : 331/360 correct, digit 8: 7/35
this model  : 355/360 correct, digit 8: 32/35
same scores : NO, this model is not the one in the report
```

รายงานบอก **331** แต่โมเดลในโฟลเดอร์ได้ **355** เพราะ Git ย้อนแค่รายงาน ไฟล์โมเดลยังเป็นของ `model-b` ถ้าส่งของแบบนี้ให้ใคร เขาจะได้รายงานของโมเดลตัวหนึ่ง กับไฟล์ของโมเดลอีกตัวหนึ่ง

![ผู้ตรวจสอบเทียบรายงานที่เขียนว่า 331 กับโมเดลที่ได้ 355](../assets/auditor.jpg)

**ข. ดูว่า DVC เห็นอะไร**

```bash
dvc status
```

![LAB 9 ขั้น 2ข ดูว่า DVC เห็นอะไร](images/lab9-02b.gif)

```text
$ dvc status
raw.csv.dvc:
	changed outs:
		not in cache:       raw.csv
prepare:
	changed deps:
		modified:           raw.csv
	changed outs:
		not in cache:       train.csv
train:
	changed deps:
		modified:           train.csv
	changed outs:
		not in cache:       model.joblib
evaluate:
	changed deps:
		modified:           model.joblib
```

ทุกขั้นไม่ตรงกับที่บันทึกไว้ และ `not in cache` บอกว่าเครื่องนี้ยังไม่เคยมีไฟล์ของ `model-a`

**ค. รับไฟล์ของ model-a**

```bash
dvc pull
python audit.py
```

![LAB 9 ขั้น 2ค รับไฟล์ของ model-a](images/lab9-02c.gif)

```text
$ dvc pull
M       model.joblib
M       raw.csv
M       train.csv
3 files fetched and 3 files modified
$ python audit.py
report says : 331/360 correct, digit 8: 7/35
this model  : 331/360 correct, digit 8: 7/35
same scores : YES
good enough : NO, digit 8 must reach 80%
```

ดึงเพิ่มแค่ 3 ไฟล์ เพราะ `test.csv` เป็นไฟล์เดิม คราวนี้คะแนนตรงกับรายงาน และยังไม่ผ่านเกณฑ์เหมือนที่มินบันทึกไว้ **กู้สำเร็จ กับโมเดลไม่ผ่านเกณฑ์ เป็นจริงพร้อมกันได้**

## 3. แสดงหลักฐาน

คะแนนเท่ากันอย่างเดียวยังไม่พอ เพราะโมเดลคนละตัวอาจได้คะแนนเท่ากันได้ ต้องมีหลักฐานอีกสองอย่าง

```bash
git status
dvc status
```

![LAB 9 ขั้น 3 แสดงหลักฐาน](images/lab9-03a.gif)

```text
$ git status
HEAD detached at model-a
nothing to commit, working tree clean
$ dvc status
Data and pipelines are up to date.
```

**ตรวจผล** `working tree clean` แปลว่ารายงานไม่ถูกแก้ และ `up to date` แปลว่าไฟล์ทุกตัวตรงกับรหัสใน `dvc.lock`

## 4. กลับไป model-b

```bash
git switch -q main
dvc checkout
python audit.py
```

![LAB 9 ขั้น 4 กลับไป model-b](images/lab9-04a.gif)

```text
$ git switch -q main
$ dvc checkout
M       model.joblib
M       raw.csv
M       train.csv
$ python audit.py
report says : 355/360 correct, digit 8: 32/35
this model  : 355/360 correct, digit 8: 32/35
same scores : YES
good enough : YES
```

ใช้ `dvc checkout` ได้เลย เพราะเครื่องนี้มีครบทั้งสองรุ่นแล้ว

## ทางลัดที่ทำให้ตรวจผิด

กรอบนี้ให้อ่าน ไม่ต้องทำตาม ตอนอยู่ที่ `model-a` แล้วคะแนนไม่ตรง ถ้าสั่ง `dvc repro` แทน `dvc pull` จะได้ผลแบบนี้

| ตรวจด้วย | ได้ผล |
|---|---|
| `python audit.py` | 355/360 คะแนนตรงกับรายงาน และผ่านเกณฑ์ |
| `dvc status` | `up to date` |
| `git status` | **`modified`** สามไฟล์ คือ `dvc.lock`, `metrics.json`, `raw.csv.dvc` |

DVC เห็นข้อมูลของ `model-b` ในโฟลเดอร์ จึงสร้างรายงานใหม่ให้ตรงกับข้อมูลนั้น กลายเป็นว่า**รายงานถูกแก้ให้ตรงกับไฟล์ผิดรุ่น** มีแค่ `git status` ที่จับได้ จำไว้ว่า `dvc repro` คือสร้างใหม่ ส่วน `dvc pull` กับ `dvc checkout` คือเอาของเดิมคืน

## สรุป

| อยากได้ | ใช้ |
|---|---|
| ผลใหม่จากโค้ดหรือข้อมูลที่เปลี่ยน | `dvc repro` |
| ของเดิมตาม tag และเครื่องนี้เคยมี | `git switch --detach` แล้ว `dvc checkout` |
| ของเดิมตาม tag แต่เครื่องนี้ไม่เคยมี | `git switch --detach` แล้ว `dvc pull` |

> ถ้าเจ้าของงานลืมส่งข้อมูลของรุ่นเก่า `dvc status -c` จะไม่เตือน เพราะตรวจเฉพาะรุ่นที่เปิดอยู่ ให้ใช้ `dvc push --all-tags` เพื่อส่งของทุก tag

<a id="homework"></a>

## งานส่งท้ายบท · ด่านตรวจข้อมูล

ไปรษณีย์ส่งข้อมูลรอบที่ 4 มา แต่เครื่องสแกนเสีย ภาพฝึกราวหนึ่งในสามมีค่าจุดเพี้ยน ปัญหาคือ**ไม่มีใครเห็น** เพราะโมเดลที่ฝึกจากข้อมูลนี้ยังผ่านเกณฑ์ทั้งสองข้อ

![ด่าน validate ปิดกั้นซองที่เสียไว้ก่อนถึงเครื่อง prepare](../assets/validate-gate.jpg)

ทำต่อในโฟลเดอร์ `min` โดยแก้ `prepare.py` และ `dvc.yaml` ได้

> ⚠️ อย่า commit ระหว่างที่ `raw.csv` ยังเป็นข้อมูลรอบที่ 4 ให้ commit ครั้งเดียวในข้อ 5

1. แตก branch ชื่อ `homework` แล้วรับข้อมูลด้วย `python ../inbox.py 4` สั่ง `dvc repro` กับ `python audit.py` และจดคะแนนที่ได้
2. หาว่าข้อมูลผิดปกติอย่างไร (ค่าจุด `p0` ถึง `p63` ที่ถูกต้องอยู่ระหว่าง 0 ถึง 16)
3. เขียน `validate.py` ที่ตรวจ `raw.csv` ถ้าพบค่าผิดให้จบด้วย `sys.exit("ข้อความ")` ถ้าข้อมูลดีให้เขียน `checked.csv` ที่มีเนื้อหาเหมือน `raw.csv` ทุกแถว
4. เพิ่มขั้น `validate` ลงในสูตร โดยออกแบบให้ `prepare` **ต้องรอ** `validate` เสมอ ทดสอบด้วย `dvc repro train` ซึ่งทำเฉพาะขั้น `train` กับทุกขั้นที่ `train` ต้องพึ่ง ข้อมูลรอบที่ 4 ต้องหยุดที่ `validate` และต้องไม่เห็น `Running stage 'train'` แล้วสั่ง `python audit.py` ดูอีกครั้ง
5. รับข้อมูลรอบที่ 3 กลับมา ให้ `dvc repro` ผ่านครบทุกขั้น แล้ว commit และส่งทั้งสองช่องทาง (`dvc push` กับ `git push origin homework`)
6. ตรวจงานตัวเองจาก clone ใหม่ โดยอยู่ในโฟลเดอร์ `min`

```bash
bash ../files/homework/check.sh homework
```

**สิ่งที่ส่ง** ภาพหน้าจอของตัวตรวจที่ผ่านครบ 6 ข้อ ไฟล์ `dvc.yaml`, `validate.py` และ `prepare.py` พร้อมคำตอบสามข้อนี้ด้วยคำพูดของตัวเอง

1. ทำไมคะแนนจึงไม่เตือนเราว่าข้อมูลเสีย
2. DVC รู้ได้อย่างไรว่าต้องทำ `validate` ก่อน `prepare` ถ้าสลับบรรทัดใน `dvc.yaml` ลำดับจะเปลี่ยนไหม
3. หลัง `validate` หยุด pipeline แล้ว `python audit.py` ยังบอกว่าผ่านเกณฑ์ เพราะอะไร

| เกณฑ์ | คะแนน |
|---|---|
| ตัวตรวจข้อ 1–3 รับงานจาก clone ใหม่ได้ Git สะอาด และข้อมูลดีผ่านครบ | 30 |
| ตัวตรวจข้อ 4–6 ข้อมูลเสียหยุดที่ `validate` และไม่มีการฝึก | 40 |
| คำตอบสามข้อ | 30 |
