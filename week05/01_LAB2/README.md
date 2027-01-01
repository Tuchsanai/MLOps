# LAB 2 · ใบแก้ไขมาถึง ข้อมูลจึงมีสองรุ่น

[← LAB 1](../00_LAB1/README.md) · [LAB 3 →](../../week06/00_LAB3/README.md)

## วัตถุประสงค์

เช้าวันจันทร์ ก้องรันโปรแกรมเดิมกับจดหมาย 20 ซองเดิม แต่ได้ผลตรงข้ามกับรายงานของมิน

| | A ถูก | B ถูก | A อ่านผิด | B อ่านผิด |
|---|---|---|---|---|
| รายงานวันศุกร์ของมิน | **19/20** | 18/20 | M17 | M07, M17 |
| ผลวันจันทร์ของก้อง | 18/20 | **19/20** | M07, M17 | M17 |

โค้ดไม่เปลี่ยน คำทำนายไม่เปลี่ยน แล้วอะไรเปลี่ยน แล็บนี้มินหาสาเหตุ เก็บข้อมูลรุ่นใหม่ แล้วย้อนกลับไปทำรายงานวันศุกร์ซ้ำให้ได้

เมื่อจบแล็บ ผู้เรียนจะสามารถ

1. ใช้ `dvc status` ดูว่าข้อมูลเปลี่ยนไปจากที่บันทึกไว้หรือไม่
2. เก็บข้อมูลรุ่นใหม่โดยรุ่นเก่าไม่หาย
3. ย้อนทั้งโค้ดและข้อมูลกลับไปรุ่นเก่าด้วย `git switch` ตามด้วย `dvc checkout`

## ทฤษฎีที่ใช้ในแล็บนี้

Git ย้ายได้เฉพาะของที่ Git เก็บ คือโค้ดและ**บัตรรับฝาก** ส่วนตัวข้อมูลต้องให้ DVC ไปหยิบจากห้องเก็บของมาให้ตรงกับบัตร

| คำสั่ง | ถามหรือทำอะไร | ฝึกในขั้น |
|---|---|---|
| `git status` | โค้ดและบัตรเปลี่ยนไหม | 2 |
| `dvc status` | ตัวข้อมูลตรงกับบัตรไหม | 2, 4 |
| `dvc add ไฟล์` | เก็บข้อมูลรุ่นนี้ แล้วออกบัตรใบใหม่ | 3 |
| `dvc checkout` | หยิบข้อมูลที่ตรงกับบัตรใบปัจจุบันมาวาง | 4, 5 |

## ภาพรวมของแล็บ

| ส่วน | ทำอะไร | ทำในขั้น |
|---|---|---|
| หาสาเหตุ | ดูว่าผลสลับกันที่ซองไหน แล้วดูลายมือบนซองนั้น | 1 |
| แก้เฉลย | แก้หนึ่งบรรทัด แล้วถาม Git กับ DVC ว่าเห็นอะไร | 2 |
| เก็บรุ่นใหม่ | ออกบัตรใบใหม่ commit และติดป้าย `report-2` | 3 |
| ย้อนกลับ | ทำรายงานวันศุกร์ซ้ำ | 4 |
| ตรวจผล | กลับมารุ่นปัจจุบัน | 5 |

## เริ่มแล็บ · ล็อกอินเข้า devtools

เปิด **Windows PowerShell** แล้วพิมพ์คำสั่งนี้ (ถ้าหน้าต่าง SSH จาก LAB 1 ยังเปิดอยู่ ใช้ต่อได้เลย)

```powershell
ssh -p 2222 root@localhost
```

ใส่รหัสผ่าน `passwd` เมื่อเห็น `root@devtools` แปลว่าเข้ามาแล้ว คำสั่งต่อจากนี้พิมพ์ใน devtools ทั้งหมด ในแล็บนี้**คุณคือมิน**

## 1. หาว่าอะไรเปลี่ยน

**ก. รันรายงานของมินอีกครั้ง**

```bash
cd /workspace/mail-lab/min
git status
python score.py
```

![LAB 2 ขั้น 1ก รันรายงานของมินอีกครั้ง](images/lab2-01a.gif)

```text
$ git status
On branch main
nothing to commit, working tree clean
$ python score.py
A  19/20  wrong: M17
B  18/20  wrong: M07, M17
```

เครื่องของมินยังได้ผลเดิม ให้เทียบรายชื่อซองที่อ่านผิดกับผลของก้องในตารางด้านบน **ซองไหนที่ผลสลับกัน**

**ข. ดูซองที่ต้องสงสัย**

คำตอบคือ M07 `grep` ค้นหาบรรทัดที่มีข้อความนี้ในทั้งสองไฟล์

```bash
grep M07 answers.csv predictions.csv
```

![LAB 2 ขั้น 1ข ดูซองที่ต้องสงสัย](images/lab2-01b.gif)

```text
$ grep M07 answers.csv predictions.csv
answers.csv:M07,10900
predictions.csv:M07,10900,10400
```

เฉลยของมินบอกว่า `10900` โมเดล A อ่านได้ `10900` ส่วน B อ่านได้ `10400` ลองดูลายมือบนซองจริงแล้วตัดสินเอง

![ลายมือบนซอง M07](../assets/m07.png)

บนซองเขียนว่า **10400** เฉลยของมินต่างหากที่กรอกผิด ไปรษณีย์ส่งใบแก้ไขมาเมื่อเช้า ก้องจึงแก้เฉลยในเครื่องตัวเองแล้วรันใหม่ แต่แก้ทับไฟล์เดิมโดยไม่ได้เก็บรุ่นเก่าไว้ มินจะทำให้ถูกวิธี

## 2. แก้เฉลย

**ก. แก้หนึ่งบรรทัดแล้วนับคะแนนใหม่**

```bash
sed -i 's/M07,10900/M07,10400/' answers.csv
python score.py
```

![LAB 2 ขั้น 2ก แก้หนึ่งบรรทัดแล้วนับคะแนนใหม่](images/lab2-02a.gif)

```text
$ sed -i 's/M07,10900/M07,10400/' answers.csv
$ python score.py
A  18/20  wrong: M07, M17
B  19/20  wrong: M17
```

คะแนนพลิกเหมือนของก้อง ทั้งที่**ไม่มีใครฝึกโมเดลใหม่เลย** แก้เฉลยช่องเดียวก็เปลี่ยนข้อสรุปของรายงานได้

**ข. ถาม Git ว่ามีอะไรเปลี่ยนไหม**

ลองทายก่อนกด Enter

```bash
git status
```

![LAB 2 ขั้น 2ข ถาม Git ว่ามีอะไรเปลี่ยนไหม](images/lab2-02b.gif)

```text
$ git status
On branch main
nothing to commit, working tree clean
```

Git ตอบว่า `working tree clean` เพราะ Git เก็บแค่บัตร และบัตรยังเป็นใบเดิม

**ค. ถาม DVC**

```bash
dvc status
```

![LAB 2 ขั้น 2ค ถาม DVC](images/lab2-02c.gif)

```text
$ dvc status
answers.csv.dvc:
	changed outs:
		modified:           answers.csv
```

`modified: answers.csv` แปลว่าตัวข้อมูลไม่ตรงกับบัตรแล้ว เรื่องของข้อมูลต้องถาม DVC

## 3. เก็บข้อมูลรุ่นใหม่

**ก. ออกบัตรใบใหม่**

```bash
dvc add answers.csv
git diff
```

![LAB 2 ขั้น 3ก ออกบัตรใบใหม่](images/lab2-03a.gif)

```text
$ dvc add answers.csv

To track the changes with git, run:

        git add answers.csv.dvc

To enable auto staging, run:

        dvc config core.autostage true
$ git diff
diff --git a/answers.csv.dvc b/answers.csv.dvc
index 43dab82..b7afcf7 100644
--- a/answers.csv.dvc
+++ b/answers.csv.dvc
@@ -1,5 +1,5 @@
 outs:
-- md5: b9c17ec8b9a68fa529a4a832abf6d794
+- md5: 33c3fbf0db9e84a41ff152d0f47a1eb8
   size: 212
   hash: md5
   path: answers.csv
```

ในบัตรเปลี่ยนแค่บรรทัด `md5` ส่วน `size` ยังเป็น 212 เท่าเดิม ขนาดไฟล์จึงบอกไม่ได้ว่าข้อมูลเปลี่ยน แต่รหัสบอกได้

**ข. commit แล้วติดป้าย**

```bash
git add answers.csv.dvc
git commit -m "Correct M07"
git tag report-2
git log --oneline
```

![LAB 2 ขั้น 3ข commit แล้วติดป้าย](images/lab2-03b.gif)

```text
$ git add answers.csv.dvc
$ git commit -m "Correct M07"
[main 5b539ec] Correct M07
 1 file changed, 1 insertion(+), 1 deletion(-)
$ git tag report-2
$ git log --oneline
5b539ec (HEAD -> main, tag: report-2) Correct M07
da733f9 (tag: report-1) Friday report
```

ตอนนี้มีสองรายงาน `report-1` คือวันศุกร์ และ `report-2` คือวันจันทร์

**ค. ข้อมูลรุ่นเก่ายังอยู่ไหม**

```bash
find .dvc/cache -type f
```

![LAB 2 ขั้น 3ค ข้อมูลรุ่นเก่ายังอยู่ไหม](images/lab2-03c.gif)

```text
$ find .dvc/cache -type f
.dvc/cache/files/md5/33/c3fbf0db9e84a41ff152d0f47a1eb8
.dvc/cache/files/md5/b9/c17ec8b9a68fa529a4a832abf6d794
```

มีสองไฟล์ ไฟล์ที่ขึ้นต้นด้วย `b9` คือเฉลยของวันศุกร์ที่เก็บไว้ใน LAB 1 ส่วนอีกไฟล์คือของวันจันทร์

## 4. หัวหน้าขอดูรายงานวันศุกร์

**ก. ย้อนด้วย Git**

Week 04 เราย้อนไปรุ่นที่ติดป้ายไว้ด้วย `git switch --detach` ลองทายก่อนว่าหลังย้อนแล้ว **A หรือ B จะได้คะแนนสูงกว่า**

```bash
git switch --detach report-1
python score.py
```

![LAB 2 ขั้น 4ก ย้อนด้วย Git](images/lab2-04a.gif)

```text
$ git switch --detach report-1
HEAD is now at da733f9 Friday report
$ python score.py
A  18/20  wrong: M07, M17
B  19/20  wrong: M17
```

**B ยังสูงกว่า** ทั้งที่ย้อนมาวันศุกร์แล้ว

**ข. หาว่าทำไม**

```bash
grep md5 answers.csv.dvc
md5sum answers.csv
dvc status
```

![LAB 2 ขั้น 4ข หาว่าทำไม](images/lab2-04b.gif)

```text
$ grep md5 answers.csv.dvc
- md5: b9c17ec8b9a68fa529a4a832abf6d794
  hash: md5
$ md5sum answers.csv
33c3fbf0db9e84a41ff152d0f47a1eb8  answers.csv
$ dvc status
answers.csv.dvc:
	changed outs:
		modified:           answers.csv
```

บัตรกลับไปเป็นของวันศุกร์แล้ว (`b9c17…`) แต่ตัวข้อมูลในโฟลเดอร์ยังเป็นของวันจันทร์ เพราะ `git switch` ย้ายได้แค่บัตร

**ค. ให้ DVC หยิบข้อมูลที่ตรงกับบัตร**

```bash
dvc checkout
python score.py
```

![LAB 2 ขั้น 4ค ให้ DVC หยิบข้อมูลที่ตรงกับบัตร](images/lab2-04c.gif)

```text
$ dvc checkout
M       answers.csv
$ python score.py
A  19/20  wrong: M17
B  18/20  wrong: M07, M17
```

`M` หน้าชื่อไฟล์แปลว่าไฟล์ถูกเปลี่ยน คราวนี้ได้ A 19/20, B 18/20 ตรงกับที่จดไว้ใน LAB 1 **รายงานวันศุกร์ทำซ้ำได้แล้ว**

## 5. กลับมารุ่นปัจจุบัน

ขากลับก็ต้องสั่งสองคำสั่งเหมือนกัน

```bash
git switch main
dvc checkout
python score.py
dvc status
```

![LAB 2 ขั้น 5 กลับมารุ่นปัจจุบัน](images/lab2-05a.gif)

```text
$ git switch main
Previous HEAD position was da733f9 Friday report
Switched to branch 'main'
$ dvc checkout
M       answers.csv
$ python score.py
A  18/20  wrong: M07, M17
B  19/20  wrong: M17
$ dvc status
Data and pipelines are up to date.
```

**ตรวจผล** ได้ A 18/20, B 19/20 และ DVC ตอบว่า `Data and pipelines are up to date.` แปลว่าข้อมูลตรงกับบัตร

## โจทย์ฝึก

**ข้อ 1** เผลอลบ `answers.csv` จะเอากลับมาอย่างไร

<details><summary>ดูเฉลย</summary>

```bash
rm answers.csv
dvc status
dvc checkout
python score.py
```

```text
$ rm answers.csv
$ dvc status
answers.csv.dvc:
	changed outs:
		deleted:            answers.csv
$ dvc checkout
A       answers.csv
$ python score.py
A  18/20  wrong: M07, M17
B  19/20  wrong: M17
```

`dvc checkout` หยิบข้อมูลที่ตรงกับบัตรมาวางให้ใหม่ คล้ายกับ `git restore` ที่ใช้กู้โค้ดใน Week 04

</details>

## สรุป

- แก้ข้อมูลแล้ว `git status` ไม่เห็น ต้องถามด้วย `dvc status`
- เก็บรุ่นใหม่ด้วย `dvc add` แล้ว commit ไฟล์ `.dvc`
- ย้อนรุ่นในแล็บนี้ใช้คู่กัน **`git switch`** เปลี่ยนบัตร แล้ว **`dvc checkout`** หยิบข้อมูลจากห้องเก็บของให้ตรงกับบัตร
- อย่าลบโฟลเดอร์ `mail-lab` Week 06 จะทำต่อ

## เขียนคำทายไว้ก่อนจบสัปดาห์

ถ้าก้อง `git clone` โปรเจกต์ของมินตอนนี้ **เขาจะทำรายงานวันศุกร์ได้ไหม เพราะอะไร** เขียนคำตอบเก็บไว้ สัปดาห์หน้าจะได้รู้ว่าทายถูกไหม
