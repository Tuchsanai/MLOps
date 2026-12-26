# LAB 4 · แก้ conflict เมื่อสองคนแก้บรรทัดเดียวกัน

[← LAB 3](../02_LAB3/README.md) · [Week 03](../README.md) · [LAB 5 →](../04_LAB5/README.md)

## วัตถุประสงค์

ใน LAB 3 สองคนแก้คนละไฟล์ Git จึงรวมให้เอง คราวนี้มินกับก้องแก้ค่า `k` ใน `params.json` **บรรทัดเดียวกัน** เป็นคนละค่า Git เลือกให้ไม่ได้ว่าใครถูก จึงหยุดรอให้เราตัดสิน เรียกว่า **conflict**

![มินถือ k = 15 ก้องถือ k = 75 ทั้งคู่ชี้ที่ params.json แผ่นเดียวกัน](images/lab4-conflict.png)

เมื่อจบแล็บ ผู้เรียนจะสามารถ

1. บอกได้ว่า conflict เกิดเมื่อไร และไม่ใช่ความเสียหายของโปรเจกต์
2. อ่านเครื่องหมาย `<<<<<<<` `=======` `>>>>>>>`
3. ยกเลิก merge กลับไปจุดเดิมด้วย `git merge --abort`
4. แก้ conflict โดยใช้คะแนนของโมเดลช่วยตัดสิน แล้ว commit ให้จบ

## ทฤษฎีที่ใช้ในแล็บนี้

![ตารางเทียบสามรุ่นของแต่ละไฟล์ params.json แก้บรรทัดเดียวกันเป็นคนละค่าจึงชน](images/lab4-theory.png)

ตอน merge Git หา commit ล่าสุดที่สองฝั่งมีร่วมกัน เรียกว่า **จุดแยก (merge base)** แล้วเทียบสามรุ่น คือ จุดแยก ฝั่งเรา และฝั่งที่ดึงเข้ามา

| เทียบกับจุดแยกแล้วพบว่า | Git ทำอะไร |
|---|---|
| แก้ฝั่งเดียว | เอาฝั่งที่แก้ |
| แก้ทั้งสองฝั่ง คนละส่วนของไฟล์ (ไม่ติดกัน) | รวมทั้งสองให้ |
| แก้ทั้งสองฝั่ง บรรทัดเดียวกันหรือติดกัน ไม่เหมือนกัน | หยุดรอให้คนตัดสิน คือ **conflict** |

เมื่อ Git หยุดรอ มีทางไปสองทาง คือ**ถอย**ด้วย `git merge --abort` (ขั้น 5) หรือ**แก้ให้จบ**ด้วย แก้ไฟล์ → รัน → `git add` → `git commit` (ขั้น 6) อ่านเพิ่มในสไลด์หน้า [32–34](../Week03_Git_Slides.html#32)

## ภาพรวมของแล็บ

![ภาพรวม LAB 4 แบ่งเป็น 5 ส่วน: 1 เริ่มแล็บ · 2 แก้บรรทัดเดียวกัน · 3 เจอ conflict · 4 แก้แล้วรวม · 5 ตรวจว่า main ได้ 0.981](images/lab4-overview.png)

ภาพแบ่งงานเป็น 5 ส่วน ให้เดินตามถนนตามเลข 1–5 คู่มือนี้แบ่งงานในภาพเป็น 7 ขั้นให้ลงมือทำตาม ทำต่อในโฟลเดอร์ `/workspace/wine-lab` จาก LAB 3

| ส่วนในภาพ | ทำอะไร | ทำในขั้น | สไลด์หน้า |
| --- | --- | --- | --- |
| 1 · เริ่มแล็บ | ล็อกอินผ่าน SSH แล้วเข้าโฟลเดอร์ `wine-lab` | เริ่มแล็บ | [35](../Week03_Git_Slides.html#35) |
| 2 · แก้บรรทัดเดียวกัน | มินลอง k=11 แล้วตั้ง k=15 ได้ 0.981 ส่วนก้องตั้ง k=75 ได้ 0.870 | 1–2 | [36](../Week03_Git_Slides.html#36) |
| 3 · เจอ conflict | merge แล้วชน อ่านเครื่องหมาย แล้วถอยกลับ | 3–5 | [37](../Week03_Git_Slides.html#37) |
| 4 · แก้แล้วรวม | เลือก k=15 จากคะแนน แล้ว `add` และ `commit` | 6 | [38](../Week03_Git_Slides.html#38) |
| 5 · ตรวจผล | `main` ได้ 0.981 แล้วลบ branch | 7 | [38–39](../Week03_Git_Slides.html#38) |

## เริ่มแล็บ · ล็อกอินเข้า devtools

เปิด **Windows PowerShell** แล้วพิมพ์คำสั่งนี้ (ถ้าหน้าต่าง SSH จาก LAB 3 ยังเปิดอยู่ ใช้ต่อได้เลย)

```powershell
ssh -p 2222 root@localhost
```

![หน้าต่าง PowerShell จริง พิมพ์ ssh -p 2222 root@localhost ใส่รหัสผ่าน แล้วตรวจโฟลเดอร์ wine-lab ก่อนเริ่ม LAB 4](images/lab4-ssh.gif)

ใส่รหัสผ่าน `passwd` (พิมพ์แล้วไม่ขึ้นบนจอ) เมื่อเห็น `root@devtools` แปลว่าเข้ามาแล้ว ถ้าขึ้น `Connection refused` ให้พิมพ์ `docker start devtools` ใน PowerShell ก่อน คำสั่งต่อจากนี้พิมพ์ใน devtools ทั้งหมด

ในภาพเข้าโฟลเดอร์ `wine-lab` แล้วตรวจต่อด้วย `git status` และ `git branch` เครื่องของคุณต้องอยู่บน `main` (ถ้าไม่ใช่ ให้พิมพ์ `git switch main`) ขึ้น `working tree clean` และมี branch `main` อันเดียว เหมือนกัน

## 1. มินลองค่า k บน branch

**ก. แยก branch ไว้ทดลอง**

เข้า `wine-lab` ตรวจว่าไม่มีงานค้าง แล้วสร้าง `min-k15` พร้อมสลับไปทันที

```bash
cd /workspace/wine-lab
git status
git switch -c min-k15
```

![LAB 4 ขั้น 1ก แยก branch ไว้ทดลอง](images/lab4-01a.gif)

```text
$ git status
On branch main
nothing to commit, working tree clean
$ git switch -c min-k15
Switched to a new branch 'min-k15'
```

ขึ้น `Switched to a new branch 'min-k15'` จากนี้ commit ใหม่จะเข้า branch ของมิน ส่วน `main` อยู่ที่เดิม

**ข. ลอง k=11 แล้วบันทึก**

```bash
echo '{"k": 11}' > params.json
python train.py
git add params.json
git commit -m "Try k=11"
```

![LAB 4 ขั้น 1ข ลอง k=11 แล้วบันทึก](images/lab4-01b.gif)

```text
$ echo '{"k": 11}' > params.json
$ python train.py
k=11 Accuracy: 0.963
$ git add params.json
$ git commit -m "Try k=11"
[min-k15 5115ab0] Try k=11
 1 file changed, 1 insertion(+), 1 deletion(-)
```

ได้ `0.963` ดีกว่าเดิมที่ได้ `0.944` จึงบันทึกไว้เป็น commit แรกของ branch นี้

**ค. ลอง k=15 แล้วบันทึก**

```bash
echo '{"k": 15}' > params.json
python train.py
git add params.json
git commit -m "Set k to 15"
```

![LAB 4 ขั้น 1ค ลอง k=15 แล้วบันทึก](images/lab4-01c.gif)

```text
$ echo '{"k": 15}' > params.json
$ python train.py
k=15 Accuracy: 0.981
$ git add params.json
$ git commit -m "Set k to 15"
[min-k15 b4d2507] Set k to 15
 1 file changed, 1 insertion(+), 1 deletion(-)
```

ได้ `0.981` ดีขึ้นอีก ตอนนี้ `min-k15` มีสอง commit และค่าล่าสุดใน `params.json` คือ `k=15`

จดไว้: **มิน k=15 ได้ 0.981**

## 2. ก้องตั้ง k=75 บน main

ก้องรีบแก้บน `main` ตรง ๆ

**ก. กลับมาที่ main**

```bash
git switch main
cat params.json
```

![LAB 4 ขั้น 2ก กลับมาที่ main](images/lab4-02a.gif)

```text
$ git switch main
Switched to branch 'main'
$ cat params.json
{"k": 5}
```

ยังเป็น `k=5` เพราะงานของมินอยู่บน `min-k15`

**ข. ลอง k=75**

```bash
echo '{"k": 75}' > params.json
python train.py
```

![LAB 4 ขั้น 2ข ลอง k=75](images/lab4-02b.gif)

```text
$ echo '{"k": 75}' > params.json
$ python train.py
k=75 Accuracy: 0.870
```

ได้ `0.870`

**ค. บันทึกบน main**

```bash
git add params.json
git commit -m "Set k to 75"
```

![LAB 4 ขั้น 2ค บันทึกบน main](images/lab4-02c.gif)

```text
$ git add params.json
$ git commit -m "Set k to 75"
[main f5fa487] Set k to 75
 1 file changed, 1 insertion(+), 1 deletion(-)
```

ในวงเล็บขึ้นต้นด้วย `main` แปลว่า commit นี้เข้า `main` ของก้อง

**ง. ดูประวัติของทั้งสอง branch**

```bash
git log --oneline --graph --all
```

![LAB 4 ขั้น 2ง ดูประวัติของทั้งสอง branch](images/lab4-02d.gif)

```text
$ git log --oneline --graph --all
* f5fa487 (HEAD -> main) Set k to 75
| * b4d2507 (min-k15) Set k to 15
| * 5115ab0 Try k=11
|/
*   1c4f5b7 Merge branch 'check-data'
|\
| * dae8c15 Check class balance
| * eef02e3 Check missing values
* | 6d1d3f2 Record accuracy 0.944
* | 9fcdcc9 Add requirements
|/
* 1e4d36b Explain scaling
* 609d509 Scale features
* c1a07d4 Add README
* dcda060 Add KNN baseline
* 1c940b2 Load wine data
```

เส้นแยกเป็นสองทาง `Set k to 75` อยู่บน `main` ส่วน `Try k=11` และ `Set k to 15` อยู่บน `min-k15`

![main มี commit k=75 ส่วน min-k15 มีสอง commit คือ K1 (k=11) และ K2 (k=15)](images/lab4-02-graph-v2.png)

จุดแยกของสองฝั่งคือ `Merge branch 'check-data'` ซึ่งมี `k=5` ฝั่งมินตอนนี้เป็น 15 ฝั่งก้องเป็น 75 บรรทัดเดียวกัน คนละค่า ตรงกับกรณีสุดท้ายในตารางทฤษฎี

จดไว้: **ก้อง k=75 ได้ 0.870** ต่ำกว่าเดิมที่ได้ 0.944 คะแนนบน `main` จึงตกทันที นี่คือเหตุผลที่ควรทดลองบน branch ก่อนเสมอ

## 3. Merge แล้วเกิด conflict

**ก. รวมงานของมินเข้า main**

```bash
git merge min-k15
```

![LAB 4 ขั้น 3ก รวมงานของมินเข้า main](images/lab4-03a.gif)

```text
$ git merge min-k15
Auto-merging params.json
CONFLICT (content): Merge conflict in params.json
Automatic merge failed; fix conflicts and then commit the result.
```

ขึ้น `CONFLICT` ที่ `params.json` และ merge ยังไม่เสร็จ

**ข. ถาม Git ว่าค้างอะไรอยู่**

```bash
git status
```

![LAB 4 ขั้น 3ข ถาม Git ว่าค้างอะไรอยู่](images/lab4-03b.gif)

```text
$ git status
On branch main
You have unmerged paths.
  (fix conflicts and run "git commit")
  (use "git merge --abort" to abort the merge)

Unmerged paths:
  (use "git add <file>..." to mark resolution)
	both modified:   params.json

no changes added to commit (use "git add" and/or "git commit -a")
```

`CONFLICT` ไม่ใช่ความเสียหาย Git แค่หยุดกลางทาง และ `git status` บอกว่าต้องแก้ไฟล์ไหน (`both modified: params.json`)

## 4. อ่านเครื่องหมาย conflict

**ก. เปิดดูไฟล์ที่ชน**

```bash
cat params.json
```

![LAB 4 ขั้น 4ก เปิดดูไฟล์ที่ชน](images/lab4-04a.gif)

```text
$ cat params.json
<<<<<<< HEAD
{"k": 75}
=======
{"k": 15}
>>>>>>> min-k15
```

| บรรทัด | ความหมาย |
|---|---|
| `<<<<<<< HEAD` | เริ่มส่วนของ branch ที่เรายืนอยู่ (`main` ของก้อง) |
| `{"k": 75}` | ค่าบน `main` |
| `=======` | เส้นแบ่งสองฝั่ง |
| `{"k": 15}` | ค่าจาก branch ที่กำลังรวมเข้ามา |
| `>>>>>>> min-k15` | จบส่วนของ `min-k15` |

**ข. ลองรันทั้งที่ยังไม่แก้**

```bash
python train.py
```

![LAB 4 ขั้น 4ข ลองรันทั้งที่ยังไม่แก้](images/lab4-04b.gif)

```text
$ python train.py
Traceback (most recent call last):
  File "/workspace/wine-lab/train.py", line 8, in <module>
    k = json.load(open("params.json"))["k"]
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.12/json/__init__.py", line 293, in load
    return loads(fp.read(),
           ^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.12/json/__init__.py", line 346, in loads
    return _default_decoder.decode(s)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.12/json/decoder.py", line 337, in decode
    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.12/json/decoder.py", line 355, in raw_decode
    raise JSONDecodeError("Expecting value", s, err.value) from None
json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
```

ตอนนี้ `train.py` รันไม่ได้ เพราะเครื่องหมายเหล่านี้อยู่ในไฟล์จริง ไฟล์จึงไม่ใช่ JSON ที่ถูกต้อง เวลา Python ขึ้น error ยาว ๆ ให้อ่าน**บรรทัดสุดท้าย**ก่อน

## 5. ยังไม่พร้อมแก้ ให้ถอยกลับก่อน

**ก. ยกเลิก merge**

```bash
git merge --abort
git status
```

![LAB 4 ขั้น 5ก ยกเลิก merge](images/lab4-05a.gif)

```text
$ git merge --abort
$ git status
On branch main
nothing to commit, working tree clean
```

`git merge --abort` ยกเลิก merge ที่ค้างอยู่ ใช้ได้จนกว่าจะ commit แต่สิ่งที่แก้ค้างไว้จะหายไป `working tree clean` แปลว่าไม่มีอะไรค้างแล้ว

**ข. ตรวจไฟล์**

```bash
cat params.json
```

![LAB 4 ขั้น 5ข ตรวจไฟล์](images/lab4-05b.gif)

```text
$ cat params.json
{"k": 75}
```

ไฟล์กลับเป็น `k=75` แบบก่อนสั่ง merge

## 6. Merge อีกครั้ง แล้วเลือก k=15

สองคนดูคะแนนที่จดไว้ `k=15` ได้ 0.981 ส่วน `k=75` ได้ 0.870 จึงตกลงใช้ `k=15` วิธีแก้คือทำให้ไฟล์เหลือเฉพาะเนื้อหาที่ต้องการ และ**ไม่เหลือเครื่องหมาย conflict**

**ก. สั่ง merge อีกครั้ง**

```bash
git merge min-k15
```

![LAB 4 ขั้น 6ก สั่ง merge อีกครั้ง](images/lab4-06a.gif)

```text
$ git merge min-k15
Auto-merging params.json
CONFLICT (content): Merge conflict in params.json
Automatic merge failed; fix conflicts and then commit the result.
```

ขึ้น `CONFLICT` เหมือนเดิม คราวนี้เราจะแก้ให้จบ

**ข. แก้ไฟล์ให้เหลือค่าเดียว**

```bash
echo '{"k": 15}' > params.json
cat params.json
```

![LAB 4 ขั้น 6ข แก้ไฟล์ให้เหลือค่าเดียว](images/lab4-06b.gif)

```text
$ echo '{"k": 15}' > params.json
$ cat params.json
{"k": 15}
```

เหลือบรรทัดเดียว ไม่มีเครื่องหมายแล้ว ในไฟล์นี้มีบรรทัดเดียวจึงใช้ `echo` เขียนทับได้ ถ้าไฟล์ยาวให้เปิดด้วย `nano params.json` หรือ VS Code แล้วลบเฉพาะบรรทัดเครื่องหมายกับค่าที่ไม่ใช้

> คำตอบของ conflict ไม่จำเป็นต้องเป็นของฝั่งใดฝั่งหนึ่ง จะเอาทั้งสองฝั่งหรือเขียนใหม่ก็ได้ ขอให้ทีมตกลงกันและรันผ่าน

**ค. รันตรวจก่อนบันทึก**

```bash
python train.py
```

![LAB 4 ขั้น 6ค รันตรวจก่อนบันทึก](images/lab4-06c.gif)

```text
$ python train.py
k=15 Accuracy: 0.981
```

รันได้แล้ว และได้ `0.981`

**ง. บอก Git ว่าแก้เสร็จ**

```bash
git add params.json
git status
```

![LAB 4 ขั้น 6ง บอก Git ว่าแก้เสร็จ](images/lab4-06d.gif)

```text
$ git add params.json
$ git status
On branch main
All conflicts fixed but you are still merging.
  (use "git commit" to conclude merge)

Changes to be committed:
	modified:   params.json

```

`All conflicts fixed but you are still merging.` แปลว่าแก้ครบแล้ว เหลือแค่ commit

**จ. commit ให้ merge จบ**

```bash
git commit -m "Merge min-k15, keep k=15"
```

![LAB 4 ขั้น 6จ commit ให้ merge จบ](images/lab4-06e.gif)

```text
$ git commit -m "Merge min-k15, keep k=15"
[main 9f42869] Merge min-k15, keep k=15
```

ลำดับคือ **แก้ไฟล์ → รันตรวจ → `git add` → `git commit`**

![merge commit M2 มี Parent สองตัว คือ 6 (k=75) และ K2 (k=15)](images/lab4-06-graph-v2.png)

## 7. ตรวจประวัติแล้วลบ branch

![มินกับก้องเห็นผล k = 15 ได้ 0.981 ตรงกัน](images/lab4-fixed.png)

**ก. ตรวจว่า main ใช้ค่าที่ตกลงกัน**

```bash
cat params.json
python train.py
```

![LAB 4 ขั้น 7ก ตรวจว่า main ใช้ค่าที่ตกลงกัน](images/lab4-07a.gif)

```text
$ cat params.json
{"k": 15}
$ python train.py
k=15 Accuracy: 0.981
```

`main` มี `k=15` และได้ `0.981`

**ข. ดูประวัติ**

```bash
git log --oneline --graph
```

![LAB 4 ขั้น 7ข ดูประวัติ](images/lab4-07b.gif)

```text
$ git log --oneline --graph
*   9f42869 (HEAD -> main) Merge min-k15, keep k=15
|\
| * b4d2507 (min-k15) Set k to 15
| * 5115ab0 Try k=11
* | f5fa487 Set k to 75
|/
*   1c4f5b7 Merge branch 'check-data'
|\
| * dae8c15 Check class balance
| * eef02e3 Check missing values
* | 6d1d3f2 Record accuracy 0.944
* | 9fcdcc9 Add requirements
|/
* 1e4d36b Explain scaling
* 609d509 Scale features
* c1a07d4 Add README
* dcda060 Add KNN baseline
* 1c940b2 Load wine data
```

สองเส้นกลับมารวมกันที่ `Merge min-k15, keep k=15` ซึ่งอยู่บนสุด

**ค. ลบ branch ที่รวมแล้ว**

```bash
git branch -d min-k15
git branch
```

![LAB 4 ขั้น 7ค ลบ branch ที่รวมแล้ว](images/lab4-07c.gif)

```text
$ git branch -d min-k15
Deleted branch min-k15 (was b4d2507).
$ git branch
* main
```

**ตรวจผล** `main` ได้ `0.981` งานของทั้งสองคนยังอยู่ในประวัติครบ และเหลือ branch `main` อันเดียว

> คะแนนนี้วัดจากชุดทดสอบ 54 แถวชุดเดียว ใช้เทียบในแล็บได้ แต่ในงานจริงควรเลือก `k` ด้วยชุด validation หรือ cross-validation แล้วเก็บชุดทดสอบไว้วัดครั้งสุดท้าย

## สรุป

- conflict มักเกิดเมื่อสอง branch แก้**บรรทัดเดียวกันหรือบรรทัดติดกัน**ไม่เหมือนกัน
- แก้ไฟล์ให้ไม่เหลือเครื่องหมาย → รัน → `add` → `commit`
- ก่อน commit ถอยได้ด้วย `git merge --abort` แต่สิ่งที่แก้ค้างไว้จะหายไป

[LAB 5 · Pull Request บน GitHub →](../04_LAB5/README.md)
