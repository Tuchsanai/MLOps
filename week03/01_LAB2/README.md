# LAB 2 · เปลี่ยนชื่อและลบ branch

[← LAB 1](../00_LAB1/README.md) · [Week 03](../README.md) · [LAB 3 →](../02_LAB3/README.md)

## วัตถุประสงค์

การทดลองโมเดลส่วนใหญ่ไม่ได้ผลดีขึ้น ถ้าเก็บ branch ไว้ทุกอัน ทีมจะจำไม่ได้ว่าอันไหนยังใช้อยู่ แล็บนี้**ก้อง**ลองตั้ง `k` สูงมาก ได้ผลแย่ลง จึงต้องเปลี่ยนชื่อ branch ให้สื่อความหมาย แล้วลบทิ้งอย่างปลอดภัย

เมื่อจบแล็บ ผู้เรียนจะสามารถ

1. สร้างและสลับ branch ในคำสั่งเดียวด้วย `git switch -c`
2. เปลี่ยนชื่อ branch ด้วย `git branch -m` ทั้ง branch ที่กำลังใช้และ branch อื่น
3. อธิบายได้ว่าทำไมลบ branch ที่กำลังใช้อยู่ไม่ได้
4. เลือกใช้ `git branch -d` กับ `git branch -D` ได้ถูกสถานการณ์

## ทฤษฎีที่ใช้ในแล็บนี้

![จาก main ไล่ตาม Parent ไปไม่ถึง K1 คำสั่ง -d จึงไม่ลบ tune-k](images/lab2-theory.png)

branch เป็น**ป้ายชื่อ**ที่ชี้ commit ไม่ใช่กล่องที่เก็บ commit ไว้ข้างใน การเปลี่ยนชื่อหรือลบ branch จึงเปลี่ยนที่ชื่อเท่านั้น ลบ branch ที่ merge แล้ว commit จึงไม่หายตาม เพราะ `main` ยังไล่ย้อนไปถึง

ก่อนลบด้วย `-d` Git ถามว่า “จาก HEAD ไล่ย้อนตาม Parent ไปถึง commit นั้นไหม”

| คำตอบ | ผลของ `-d` | เจอในขั้น |
|---|---|---|
| ไล่ถึง | ลบได้ หายแค่ชื่อ commit ยังอยู่ในประวัติ | 2 |
| ไล่ไม่ถึง | ไม่ลบ ขึ้น `not fully merged` เพื่อเตือนว่างานนี้ยังไม่ได้รวมเข้า branch ที่เราอยู่ | 8 |
| ไล่ไม่ถึง แต่ตั้งใจทิ้ง | ใช้ `-D` ลบชื่อทันที | 9 |

อ่านเพิ่มในสไลด์หน้า [15–16](../Week03_Git_Slides.html#15) (ใช้โปรเจกต์ตัวอย่างในสไลด์ ไม่ใช่ `wine-lab`)

## ภาพรวมของแล็บ

![ภาพรวม LAB 2 แบ่งเป็น 5 ส่วน: 1 เริ่มแล็บ · 2 ลบแบบง่าย · 3 ทดลองค่า k · 4 ลบให้ถูกวิธี · 5 ตรวจว่า main ยังได้ 0.722](images/lab2-overview-v2.png)

ภาพแบ่งงานเป็น 5 ส่วน ให้เดินตามถนนตามเลข 1–5 คู่มือนี้แบ่งงานในภาพเป็น 9 ขั้นให้ลงมือทำตาม ทำต่อในโฟลเดอร์ `/workspace/wine-lab` จาก LAB 1

| ส่วนในภาพ | ทำอะไร | ทำในขั้น | สไลด์หน้า |
| --- | --- | --- | --- |
| 1 · เริ่มแล็บ | ล็อกอินผ่าน SSH แล้วตรวจว่าอยู่บน `main` | เริ่มแล็บ, 1 | [17](../Week03_Git_Slides.html#17) |
| 2 · ลบแบบง่าย | ลบ `idea` ที่ไม่มีงานใหม่ด้วย `-d` | 2 | [18](../Week03_Git_Slides.html#18) |
| 3 · ทดลองค่า k | สร้างและสลับด้วย `-c` ลอง 3 ค่า บันทึกครั้งละ commit ได้แย่ลง จึงตั้งชื่อใหม่ให้ชัด | 3–5 | [18](../Week03_Git_Slides.html#18) |
| 4 · ลบให้ถูกวิธี | เจอ error สองแบบ แล้วลบด้วย `-D` | 6–9 | [19–20](../Week03_Git_Slides.html#19) |
| 5 · ตรวจผล | `main` ยังได้ 0.722 และเหลือ `add-scaling` ไว้ใช้ต่อ | 9 | [19–21](../Week03_Git_Slides.html#19) |

## เริ่มแล็บ · ล็อกอินเข้า devtools

เปิด **Windows PowerShell** แล้วพิมพ์คำสั่งนี้ (ถ้าหน้าต่าง SSH จาก LAB 1 ยังเปิดอยู่ ใช้ต่อได้เลย)

```powershell
ssh -p 2222 root@localhost
```

![หน้าต่าง PowerShell จริง พิมพ์ ssh -p 2222 root@localhost ใส่รหัสผ่าน แล้วตรวจโฟลเดอร์ wine-lab ก่อนเริ่ม LAB 2](images/lab2-ssh.gif)

ใส่รหัสผ่าน `passwd` (พิมพ์แล้วไม่ขึ้นบนจอ) เมื่อเห็น `root@devtools` แปลว่าเข้ามาแล้ว ถ้าขึ้น `Connection refused` ให้พิมพ์ `docker start devtools` ใน PowerShell ก่อน คำสั่งต่อจากนี้พิมพ์ใน devtools ทั้งหมด

ในภาพเข้าโฟลเดอร์ `wine-lab` แล้วตรวจต่อด้วย `git status` และ `git branch` เครื่องของคุณต้องอยู่บน `main` (ถ้าไม่ใช่ ให้พิมพ์ `git switch main`) ขึ้น `working tree clean` และมี branch `main` กับ `add-scaling` เหมือนกัน

## 1. ตรวจจุดเริ่มต้น

**ก. เข้าโฟลเดอร์แล้วดูสถานะ**

```bash
cd /workspace/wine-lab
git status
```

![LAB 2 ขั้น 1ก เข้าโฟลเดอร์แล้วดูสถานะ](images/lab2-01a.gif)

```text
$ git status
On branch main
nothing to commit, working tree clean
```

ต้องขึ้น `On branch main` และ `working tree clean` ถ้าไม่ได้อยู่บน `main` ให้พิมพ์ `git switch main`

**ข. ดูว่ามี branch อะไร**

```bash
git branch
```

![LAB 2 ขั้น 1ข ดูว่ามี branch อะไร](images/lab2-01b.gif)

```text
$ git branch
  add-scaling
* main
```

**ตรวจผล** ต้องมีสอง branch คือ `add-scaling` กับ `main` และเครื่องหมาย `*` อยู่หน้า `main`

## 2. ลบ branch ที่ไม่มีงานใหม่ ด้วย -d

ก้องสร้าง branch `idea` ไว้แล้วเปลี่ยนใจ ยังไม่ได้ commit อะไร

**ก. สร้าง branch**

```bash
git branch idea
git branch
```

![LAB 2 ขั้น 2ก สร้าง branch](images/lab2-02a.gif)

```text
$ git branch idea
$ git branch
  add-scaling
  idea
* main
```

มี `idea` เพิ่มในรายชื่อ ส่วน `*` ยังอยู่ที่ `main`

**ข. ลบ branch**

```bash
git branch -d idea
git branch
```

![LAB 2 ขั้น 2ข ลบ branch](images/lab2-02b.gif)

```text
$ git branch -d idea
Deleted branch idea (was c1a07d4).
$ git branch
  add-scaling
* main
```

ขึ้น `Deleted branch idea` และ `idea` หายจากรายชื่อ

![git branch -d idea ลบ branch idea ส่วน commit 3 ยังอยู่](images/lab2-02-graph-v2.png)

`-d` ลบได้ทันที เพราะจาก `main` ไล่ถึง commit ที่ `idea` ชี้อยู่ (เป็นตัวเดียวกัน) การลบ branch คือ**ลบป้าย** ไม่ได้ลบ commit นั้น

## 3. สร้างและสลับในคำสั่งเดียว

`-c` ย่อมาจาก create ทำงานเท่ากับ `git branch experiment` ตามด้วย `git switch experiment`

```bash
git switch -c experiment
git branch
```

![LAB 2 ขั้น 3 สร้างและสลับในคำสั่งเดียว](images/lab2-03a.gif)

```text
$ git switch -c experiment
Switched to a new branch 'experiment'
$ git branch
  add-scaling
* experiment
  main
```

เครื่องหมาย `*` ย้ายมาอยู่หน้า `experiment` คือสร้างแล้วสลับมาให้เลย

## 4. ลองค่า k สามครั้ง บันทึกครั้งละ commit

ก้องอยากรู้ว่า `k` สูงขึ้นช่วยไหม จึงลอง 3 ค่า แต่ละค่าบันทึกเป็นหนึ่ง commit

**ก. ลอง k=31**

```bash
echo '{"k": 31}' > params.json
python train.py
git add params.json
git commit -m "Try k=31"
```

![LAB 2 ขั้น 4ก ลอง k=31](images/lab2-04a.gif)

```text
$ echo '{"k": 31}' > params.json
$ python train.py
k=31 Accuracy: 0.685
$ git add params.json
$ git commit -m "Try k=31"
[experiment 2d2c4eb] Try k=31
 1 file changed, 1 insertion(+), 1 deletion(-)
```

**ข. ลอง k=51**

```bash
echo '{"k": 51}' > params.json
python train.py
git add params.json
git commit -m "Try k=51"
```

![LAB 2 ขั้น 4ข ลอง k=51](images/lab2-04b.gif)

```text
$ echo '{"k": 51}' > params.json
$ python train.py
k=51 Accuracy: 0.685
$ git add params.json
$ git commit -m "Try k=51"
[experiment 68d0fdb] Try k=51
 1 file changed, 1 insertion(+), 1 deletion(-)
```

**ค. ลอง k=101**

```bash
echo '{"k": 101}' > params.json
python train.py
git add params.json
git commit -m "Try k=101"
```

![LAB 2 ขั้น 4ค ลอง k=101](images/lab2-04c.gif)

```text
$ echo '{"k": 101}' > params.json
$ python train.py
k=101 Accuracy: 0.667
$ git add params.json
$ git commit -m "Try k=101"
[experiment fbb6884] Try k=101
 1 file changed, 1 insertion(+), 1 deletion(-)
```

**ง. ดูประวัติ**

```bash
git log --oneline
```

![LAB 2 ขั้น 4ง ดูประวัติ](images/lab2-04d.gif)

```text
$ git log --oneline
fbb6884 (HEAD -> experiment) Try k=101
68d0fdb Try k=51
2d2c4eb Try k=31
c1a07d4 (main) Add README
dcda060 Add KNN baseline
1c940b2 Load wine data
```

มี 6 บรรทัด สามบรรทัดบนคือ `Try k=101`, `Try k=51` และ `Try k=31` ต่อจาก `Add README`

![commit X1 X2 X3 อยู่บน experiment เท่านั้น main ยังได้ 0.722](images/lab2-04-graph-v2.png)

**ตรวจผล** `k=31` และ `k=51` ได้ `0.685` ส่วน `k=101` ได้ `0.667` ไม่มีค่าไหนดีกว่า `main` ที่ได้ `0.722` ชุดฝึกมี 124 แถว เมื่อให้เพื่อนบ้าน 101 แถวช่วยโหวต แทบทุกแถวจึงได้โหวตไม่ว่าจะใกล้หรือไกล

## 5. เปลี่ยนชื่อ branch ที่กำลังใช้

ชื่อ `experiment` ไม่บอกว่าทดลองอะไร ก้องเปลี่ยนเป็น `k101` ด้วย `-m` (move)

![ก้องลอกป้ายชื่อ experiment ออกแล้วติดป้าย k101 ลงบน commit เดิม](images/lab2-rename.png)

**ก. เปลี่ยนชื่อ**

```bash
git branch -m k101
git branch
```

![LAB 2 ขั้น 5ก เปลี่ยนชื่อ](images/lab2-05a.gif)

```text
$ git branch -m k101
$ git branch
  add-scaling
* k101
  main
```

**ข. ดูว่า commit เปลี่ยนไหม**

```bash
git log --oneline -3
```

![LAB 2 ขั้น 5ข ดูว่า commit เปลี่ยนไหม](images/lab2-05b.gif)

```text
$ git log --oneline -3
fbb6884 (HEAD -> k101) Try k=101
68d0fdb Try k=51
2d2c4eb Try k=31
```

รหัสของทั้งสาม commit เท่ากับตอนขั้นที่ 4 เปลี่ยนแค่ชื่อ branch

![git branch -m k101 เปลี่ยนแค่ชื่อ commit X1 X2 X3 ยังเป็นตัวเดิม](images/lab2-05-graph-v2.png)

## 6. ลองลบ branch ที่กำลังใช้อยู่

ผลแย่แล้วจึงอยากลบ แต่ตอนนี้ HEAD ยังชี้อยู่ที่ `k101`

```bash
git branch -d k101
```

![LAB 2 ขั้น 6 ลองลบ branch ที่กำลังใช้อยู่](images/lab2-06a.gif)

```text
$ git branch -d k101
error: cannot delete branch 'k101' used by worktree at '/workspace/wine-lab'
```

![ก้องกำลังเลื่อยกิ่ง k101 ที่ตัวเองนั่งอยู่ หุ่นยนต์รีบห้าม](images/lab2-sitting.png)

**ข้อความ error นี้คือผลที่ถูกต้อง** Git ไม่ให้ลบ branch ที่เรากำลังใช้ ต้องสลับออกไปก่อน คำว่า `used by worktree at` แปลว่าโฟลเดอร์นี้กำลังเปิด branch นี้ใช้งานอยู่

## 7. สลับออกมา แล้วเปลี่ยนชื่อจากข้างนอก

**ก. สลับกลับ main**

```bash
git switch main
```

![LAB 2 ขั้น 7ก สลับกลับ main](images/lab2-07a.gif)

```text
$ git switch main
Switched to branch 'main'
```

**ข. เปลี่ยนชื่อ branch อื่น**

เมื่ออยู่ที่ `main` แล้ว ยังเปลี่ยนชื่อ branch อื่นได้ โดยใส่ทั้ง**ชื่อเก่า**และ**ชื่อใหม่**

```bash
git branch -m k101 k101-bad
git branch
```

![LAB 2 ขั้น 7ข เปลี่ยนชื่อ branch อื่น](images/lab2-07b.gif)

```text
$ git branch -m k101 k101-bad
$ git branch
  add-scaling
  k101-bad
* main
```

![HEAD ย้ายกลับ main และ k101 เปลี่ยนชื่อเป็น k101-bad](images/lab2-07-graph-v2.png)

| คำสั่ง | เปลี่ยนชื่อ branch ไหน |
|---|---|
| `git branch -m ชื่อใหม่` | branch ที่กำลังใช้อยู่ |
| `git branch -m ชื่อเก่า ชื่อใหม่` | branch ที่ระบุ ไม่ต้องสลับไปก่อน |

## 8. ลบด้วย -d แล้ว Git เตือน

**ก. ดูกราฟก่อนลบ**

```bash
git log --oneline --graph --all
```

![LAB 2 ขั้น 8ก ดูกราฟก่อนลบ](images/lab2-08a.gif)

```text
$ git log --oneline --graph --all
* fbb6884 (k101-bad) Try k=101
* 68d0fdb Try k=51
* 2d2c4eb Try k=31
| * 1e4d36b (add-scaling) Explain scaling
| * 609d509 Scale features
|/
* c1a07d4 (HEAD -> main) Add README
* dcda060 Add KNN baseline
* 1c940b2 Load wine data
```

`k101-bad` แยกออกจาก `main` และมี 3 commit ที่ `main` ไม่มี คือ `Try k=31`, `Try k=51` และ `Try k=101`

**ข. ลองลบด้วย -d**

```bash
git branch -d k101-bad
```

![LAB 2 ขั้น 8ข ลองลบด้วย -d](images/lab2-08b.gif)

```text
$ git branch -d k101-bad
error: the branch 'k101-bad' is not fully merged
hint: If you are sure you want to delete it, run 'git branch -D k101-bad'
hint: Disable this message with "git config set advice.forceDeleteBranch false"
```

`not fully merged` แปลว่าจาก `main` ไล่ย้อนตาม Parent ไปไม่ถึง commit ที่ `k101-bad` ชี้อยู่ คืองานนี้ยังไม่ได้รวมเข้า `main` ถ้าลบ branch นี้ไป จะไม่มี branch ไหนชี้ถึงงานนั้นอีก Git จึงหยุดให้คิดก่อน

**ค. ตรวจว่า branch ยังอยู่**

```bash
git branch
```

![LAB 2 ขั้น 8ค ตรวจว่า branch ยังอยู่](images/lab2-08c.gif)

```text
$ git branch
  add-scaling
  k101-bad
* main
```

`k101-bad` ยังอยู่ครบ

## 9. ยืนยันลบด้วย -D

ก้องแน่ใจว่าไม่ใช้ผลนี้แล้ว จึงสั่งลบด้วย `-D` ตัวใหญ่

![-d มีผู้คุมห้ามไว้เมื่อยังไม่ได้ merge ส่วน -D ลบทันที](images/lab2-delete.png)

**ก. ลบด้วย -D**

```bash
git branch -D k101-bad
git branch
```

![LAB 2 ขั้น 9ก ลบด้วย -D](images/lab2-09a.gif)

```text
$ git branch -D k101-bad
Deleted branch k101-bad (was fbb6884).
$ git branch
  add-scaling
* main
```

**ข. ดูประวัติทั้งหมด**

```bash
git log --oneline --all
```

![LAB 2 ขั้น 9ข ดูประวัติทั้งหมด](images/lab2-09b.gif)

```text
$ git log --oneline --all
1e4d36b (add-scaling) Explain scaling
609d509 Scale features
c1a07d4 (HEAD -> main) Add README
dcda060 Add KNN baseline
1c940b2 Load wine data
```

`Try k=31`, `Try k=51` และ `Try k=101` หายจากรายการพร้อมกัน เพราะ Git ไล่ย้อนจากชื่อที่เหลืออยู่ไปไม่ถึง

**ค. ตรวจโมเดลบน main**

```bash
python train.py
```

![LAB 2 ขั้น 9ค ตรวจโมเดลบน main](images/lab2-09c.gif)

```text
$ python train.py
k=5 Accuracy: 0.722
```

![หลัง git branch -D ไม่มี branch ไหนชี้ถึง commit X1 X2 X3](images/lab2-09-graph-v2.png)

**ตรวจผล** `main` ยังได้ `0.722` เท่าเดิม การทดลองที่ไม่ได้ผลจึงไม่ปนอยู่ในงานจริง

<a id="delete"></a>

### เลือก -d หรือ -D

| สถานการณ์ | `-d` ตัวเล็ก | `-D` ตัวใหญ่ |
|---|---|---|
| branch ที่กำลังใช้อยู่ | ลบไม่ได้ | ลบไม่ได้ |
| งานรวมเข้า `main` แล้ว หรือไม่มี commit ใหม่ | ลบได้ | ลบได้ |
| มี commit ที่ยังไม่ได้ merge และยังไม่ได้ push | **ไม่ลบ และขึ้น error** | **ลบทันที ไม่ถาม** |

ใช้ `-d` เป็นปกติทุกครั้ง ใช้ `-D` เฉพาะเมื่อแน่ใจว่าจะทิ้งงานนั้น

> ลบผิดแล้วทำอย่างไร: ดูรหัสในวงเล็บหลังคำว่า `was` ของคำสั่งที่ลบ แล้วพิมพ์ `git branch k101-back รหัสนั้น` ทันที ป้ายใหม่จะชี้กลับไปที่ commit เดิม ชี้กลับที่ตัวล่าสุดตัวเดียว ก็ได้คืนครบทั้ง 3 commit เพราะแต่ละตัวจำ Parent ไว้

## โจทย์ฝึกลบ branch

ทุกข้อเริ่มจาก `main` ให้เลือกเองว่าจะใช้ `-d` หรือ `-D`

**ข้อ 1** สร้าง branch `try-a` แล้วเปลี่ยนใจ ยังไม่ได้ commit อะไร จะลบอย่างไร

<details><summary>ดูเฉลย</summary>

```bash
cd /workspace/wine-lab
git branch try-a
git branch -d try-a
```

```text
$ git branch try-a
$ git branch -d try-a
Deleted branch try-a (was c1a07d4).
```

ไม่มีงานใหม่จึงใช้ `-d` ได้เลย

</details>

**ข้อ 2** สร้าง `try-b` ลอง `k=3` แล้ว commit ได้คะแนนแย่กว่าเดิม จะลบอย่างไร

<details><summary>ดูเฉลย</summary>

```bash
git switch -c try-b
echo '{"k": 3}' > params.json
python train.py
git add params.json
git commit -m "Try k=3"
git switch main
git branch -d try-b
git branch -D try-b
```

```text
$ git switch -c try-b
Switched to a new branch 'try-b'
$ echo '{"k": 3}' > params.json
$ python train.py
k=3 Accuracy: 0.685
$ git add params.json
$ git commit -m "Try k=3"
[try-b f53111b] Try k=3
 1 file changed, 1 insertion(+), 1 deletion(-)
$ git switch main
Switched to branch 'main'
$ git branch -d try-b
error: the branch 'try-b' is not fully merged
hint: If you are sure you want to delete it, run 'git branch -D try-b'
hint: Disable this message with "git config set advice.forceDeleteBranch false"
$ git branch -D try-b
Deleted branch try-b (was f53111b).
```

`-d` เตือนเพราะ commit `Try k=3` ยังไม่ได้รวม เมื่อดูคะแนนแล้วแน่ใจว่าไม่ใช้จึงใช้ `-D`

</details>

**ข้อ 3** สร้าง `try-c` แล้วสลับไปในคำสั่งเดียว ยังไม่ต้อง commit จากนั้นลบ `try-c` ด้วย `-d` ทันที ทำไมขึ้น error และต้องทำอย่างไรจึงลบได้

<details><summary>ดูเฉลย</summary>

```bash
git switch -c try-c
git branch -d try-c
git switch main
git branch -d try-c
git branch
```

```text
$ git switch -c try-c
Switched to a new branch 'try-c'
$ git branch -d try-c
error: cannot delete branch 'try-c' used by worktree at '/workspace/wine-lab'
$ git switch main
Switched to branch 'main'
$ git branch -d try-c
Deleted branch try-c (was c1a07d4).
$ git branch
  add-scaling
* main
```

กำลังใช้ branch นั้นอยู่ เปลี่ยนเป็น `-D` ก็ลบไม่ได้ ต้อง `git switch main` ก่อน

</details>

## สรุป

- `-m` เปลี่ยนชื่อ · `-d` ลบแบบปลอดภัย · `-D` บังคับลบ
- ต้องสลับออกจาก branch ก่อนจึงลบได้
- ตอนจบ LAB 2 คุณอยู่บน `main` และเหลือ `add-scaling` ไว้รวมใน LAB 3

[LAB 3 · รวมงานด้วย git merge →](../02_LAB3/README.md)
