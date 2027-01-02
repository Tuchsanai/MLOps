# LAB 3 · ยกเลิก commit ที่ push แล้วด้วย git revert

[← LAB 2](../01_LAB2/README.md) · [Week 04](../README.md) · [LAB 4 →](../03_LAB4/README.md)

## วัตถุประสงค์

มินส่งงานขึ้น GitHub แล้วก้องดึงไปทำต่อ ต่อมาพบว่าจดหมายของ**ลาดกระบัง (10520)** ถูกส่งไป**หนองจอก (10530)** มี commit หนึ่งทำให้โปรแกรมอ่านผิด แต่จะใช้ `git reset` แบบ LAB 2 ไม่ได้ เพราะก้องมี commit นั้นในเครื่องแล้ว จึงต้องใช้ `git revert`

![ซองจดหมายจ่าหน้า 10520 แต่ไปอยู่ใต้ป้าย 10530 มินชี้ป้าย 10520 ก้องส่องแว่นขยายหาสาเหตุ](images/lab3-scene.png)

เมื่อจบแล็บ ผู้เรียนจะสามารถ

1. หา commit ที่เป็นสาเหตุ โดยย้าย `HEAD` ไปทดสอบทีละ commit
2. อธิบายได้ว่าเหตุใด commit ที่ push แล้วจึงไม่ควรใช้ `git reset`
3. ยกเลิกเฉพาะ commit ที่ผิดด้วย `git revert` ทั้งแบบ commit ทันทีและแบบตรวจผลก่อน โดยงานของผู้ร่วมงานไม่หาย
4. แก้ conflict ขณะ `git revert` และนำงานที่ยกเลิกแล้วกลับมาใช้ได้

## ทฤษฎีที่ใช้ในแล็บนี้

`git revert <commit>` สร้าง **commit ใหม่**ที่ทำตรงข้ามกับ commit นั้น บรรทัดที่เคยเพิ่มจะถูกลบ บรรทัดที่เคยลบจะกลับมา ส่วน commit เดิมยังอยู่ใน history

ทุกรูปแบบในตารางนี้มีขั้นให้ฝึกครบ

| รูปแบบคำสั่ง | ใช้เมื่อ | สไลด์ | ฝึกในขั้น |
|---|---|---|---|
| `git revert <commit>` | ยกเลิกผลของ commit ที่ระบุ | [17](../Week04_Git_Slides.html#17) | 6ค |
| `git revert <commit ของ Revert>` | นำงานที่ยกเลิกแล้วกลับมา | [19](../Week04_Git_Slides.html#19) | 8 |
| `git revert --no-commit <commit>` | ตรวจผลก่อนสร้าง commit | [19](../Week04_Git_Slides.html#19) | 6ก |
| `git revert --continue` | ดำเนินการต่อหลังแก้ conflict | [20](../Week04_Git_Slides.html#20) | 7ง |
| `git revert --abort` | ยกเลิกการ revert ที่ยังไม่เสร็จ | [20](../Week04_Git_Slides.html#20) | 6ข, 7ข |

เปรียบเทียบกับ LAB 2 (สไลด์หน้า [18](../Week04_Git_Slides.html#18) ฝึกในขั้น 5–6)

| | `git reset` | `git revert` |
|---|---|---|
| history เดิม | commit ไม่อยู่ใน branch แล้ว | อยู่ครบ และมี commit เพิ่มหนึ่งตัว |
| ยกเลิกเฉพาะ commit กลาง history | ไม่ได้ ต้องถอยทุก commit ที่ตามมาด้วย | ได้ |
| `git push` หลังจากนั้น | ถูกปฏิเสธ ถ้าเคย push ไปแล้ว | ได้ |
| ใช้กับ | commit ที่ยังไม่ได้ push | commit ที่ push แล้ว |

ถ้า commit ที่ตามมาแก้บรรทัดเดียวกันหรือบรรทัดติดกัน `git revert` จะหยุดรอแบบเดียวกับ conflict ใน Week 03

## ภาพรวมของแล็บ

![ภาพรวม LAB 3 แบ่งเป็น 5 ส่วน: 1 เริ่มแล็บ · 2 ส่งงานให้ทีม · 3 หา commit ที่ผิด · 4 ยกเลิกด้วย revert · 5 conflict และนำกลับ](images/lab3-overview.png)

ภาพแบ่งงานเป็น 5 ส่วน ให้เดินตามถนนตามเลข 1–5 คู่มือนี้แบ่งงานในภาพเป็น 8 ขั้น

| ส่วนในภาพ | ทำอะไร | ทำในขั้น |
|---|---|---|
| 1 · เริ่มแล็บ | ล็อกอินผ่าน SSH แล้วสร้าง repository บน GitHub | เริ่มแล็บ, 1 |
| 2 · ส่งงานให้ทีม | มินส่งงาน ก้องโคลนและทำต่อ | 2–3 |
| 3 · หา commit ที่ผิด | จดหมายไปผิดเขต ทดสอบทีละ commit | 4 |
| 4 · ยกเลิกด้วย revert | `git reset` แล้ว GitHub ปฏิเสธ จึงใช้ `git revert` | 5–6 |
| 5 · conflict และนำกลับ | แก้ conflict แล้วนำงานเดิมกลับมาปรับ อ่านผิดเหลือ 5 ตัว | 7–8 |

> ⚠️ `OWNER` ในคำสั่งและภาพเป็นชื่อสมมติ ให้เปลี่ยนเป็นชื่อบัญชี GitHub ของคุณ

ในแล็บนี้คุณทำหน้าที่เป็นทั้งสองคน โดยแยกโฟลเดอร์กัน

| คน | โฟลเดอร์ |
|---|---|
| มิน | `/workspace/digit-lab` |
| ก้อง | `/workspace/kong/digit-lab` |

## เริ่มแล็บ · ล็อกอินเข้า devtools

เปิด **Windows PowerShell** แล้วพิมพ์คำสั่งนี้ (ถ้าหน้าต่าง SSH จาก LAB 2 ยังเปิดอยู่ ใช้ต่อได้เลย)

```powershell
ssh -p 2222 root@localhost
```

ใส่รหัสผ่าน `passwd` เมื่อเห็น `root@devtools` แปลว่าเข้ามาแล้ว เปิดหน้าต่างนี้ค้างไว้ ขั้นที่ 1 ทำในเบราว์เซอร์ก่อน

## 1. สร้าง Private repository ว่างบน GitHub

ทำแบบเดียวกับ [Week 02 LAB 3](../../week02/02_LAB3/README.md) เปิด [github.com/new](https://github.com/new) แล้วตั้งค่าตามนี้

1. Repository name ใส่ `digit-lab`
2. Choose visibility เลือก **Private**
3. Add README ต้องเป็น **Off** เพราะมี history ในเครื่องแล้ว

แล้วกด **Create repository**

**เตรียม PAT:** ใช้ token จาก [Week 02 LAB 2](../../week02/01_LAB2/README.md#pat) ได้ ถ้าเป็นแบบ Fine-grained ให้เพิ่ม `digit-lab` และตั้ง **Contents: Read and write**

## 2. ส่ง main ขึ้น GitHub แล้วให้ก้องโคลน

**สถานการณ์:** ทั้งสองคนต้องมี history ชุดเดียวกัน จึงส่งผ่าน GitHub

![มินใช้ git push ส่งกล่อง commit ขึ้น GitHub แล้วก้องใช้ git clone รับชุดเดียวกันไปไว้ในเครื่อง](images/lab3-clone.jpg)

**ก. มินส่งงานขึ้น GitHub**

```bash
cd /workspace/digit-lab
git remote add origin https://github.com/OWNER/digit-lab.git
git push -u origin main
```

![LAB 3 ขั้น 2ก มินส่งงานขึ้น GitHub](images/lab3-02a.gif)

```text
$ git remote add origin https://github.com/OWNER/digit-lab.git
$ git push -u origin main
Enumerating objects: 43, done.
Counting objects: 100% (43/43), done.
Delta compression using up to 32 threads
Compressing objects: 100% (31/31), done.
Writing objects: 100% (43/43), 3.83 KiB | 3.83 MiB/s, done.
Total 43 (delta 17), reused 20 (delta 5), pack-reused 0 (from 0)
remote: Resolving deltas: 100% (17/17), done.
To https://github.com/OWNER/digit-lab.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.
```

เมื่อ Git ถาม Username ให้ใส่ชื่อบัญชี GitHub และวาง **PAT** ในช่อง Password (ไม่ขึ้นบนจอ)

ในภาพไม่มีสองบรรทัดที่ถามนี้ เพราะเครื่องที่บันทึกจำการล็อกอินไว้แล้ว ส่วนเครื่องของคุณ Git จะถามทุกครั้งที่ `push`, `pull` หรือ `clone` repository นี้ ในชุดคำสั่งที่มีสามคำสั่งนี้ ให้พิมพ์**ทีละบรรทัด** และใส่ Username กับ PAT ให้เสร็จก่อนพิมพ์บรรทัดถัดไป

**ข. ก้องโคลนไปอีกโฟลเดอร์**

`git config` ที่ไม่มี `--global` ตั้งชื่อเฉพาะโฟลเดอร์นี้ commit ของก้องจึงขึ้นชื่อ Kong

```bash
mkdir /workspace/kong
cd /workspace/kong
git clone https://github.com/OWNER/digit-lab.git
cd digit-lab
git config user.name "Kong"
git config user.email "kong@example.com"
```

![LAB 3 ขั้น 2ข ก้องโคลนไปอีกโฟลเดอร์](images/lab3-02b.gif)

```text
$ git clone https://github.com/OWNER/digit-lab.git
Cloning into 'digit-lab'...
remote: Enumerating objects: 43, done.
remote: Counting objects: 100% (43/43), done.
remote: Compressing objects: 100% (19/19), done.
remote: Total 43 (delta 17), reused 43 (delta 17), pack-reused 0 (from 0)
Receiving objects: 100% (43/43), done.
Resolving deltas: 100% (17/17), done.
$ git config user.name "Kong"
$ git config user.email "kong@example.com"
```

**ตรวจผล** ทั้งสองโฟลเดอร์มี commit 1–13 เหมือนกัน

## 3. commit ที่ผิดถูกส่งให้ทีม

**สถานการณ์:** มินคิดว่าหมึกจาง ๆ เป็นรอยเปื้อน จึงตัดทิ้งทุกจุดที่เข้มไม่ถึง 14 (จุดเข้มที่สุดคือ 16) แล้ว commit โดย**ไม่ได้ทดลองรัน**

![commit 13 ถึง 16: commit 14 Keep dark ink only เป็น commit ที่ผิด ตามด้วย 15 Add Thung Kru ของมิน และ 16 Add Bangkok Noi ของก้อง](images/lab3-graph3.png)

**ก. มินปรับภาพให้เหลือแต่หมึกเข้ม**

```bash
cd /workspace/digit-lab
cat > clean.py <<'EOF'
def clean(X):
    X = X * (X >= 14)  # keep dark ink only
    return X / 16
EOF
git add clean.py
git commit -m "Keep dark ink only"
```

![LAB 3 ขั้น 3ก มินปรับภาพให้เหลือแต่หมึกเข้ม](images/lab3-03a.gif)

```text
$ cat > clean.py <<'EOF' ...
$ git add clean.py
$ git commit -m "Keep dark ink only"
[main 71b141e] Keep dark ink only
 1 file changed, 1 insertion(+)
```

**ข. มินทำงานต่ออีก 1 commit**

```bash
echo '10140 Thung Kru' >> postcodes.txt
git add postcodes.txt
git commit -m "Add Thung Kru"
```

![LAB 3 ขั้น 3ข มินทำงานต่ออีก 1 commit](images/lab3-03b.gif)

```text
$ echo '10140 Thung Kru' >> postcodes.txt
$ git add postcodes.txt
$ git commit -m "Add Thung Kru"
[main 933f8a6] Add Thung Kru
 1 file changed, 1 insertion(+)
```

**ค. มินส่งทั้งสอง commit**

```bash
git push
```

![LAB 3 ขั้น 3ค มินส่งทั้งสอง commit](images/lab3-03c.gif)

```text
$ git push
Enumerating objects: 9, done.
Counting objects: 100% (9/9), done.
Delta compression using up to 32 threads
Compressing objects: 100% (6/6), done.
Writing objects: 100% (6/6), 652 bytes | 652.00 KiB/s, done.
Total 6 (delta 3), reused 0 (delta 0), pack-reused 0 (from 0)
remote: Resolving deltas: 100% (3/3), completed with 2 local objects.
To https://github.com/OWNER/digit-lab.git
   cefd48a..933f8a6  main -> main
```

**ง. ก้องดึงไป แล้วเพิ่มงานของตัวเอง**

```bash
cd /workspace/kong/digit-lab
git pull
echo '10700 Bangkok Noi' >> postcodes.txt
git add postcodes.txt
git commit -m "Add Bangkok Noi"
git push
```

![LAB 3 ขั้น 3ง ก้องดึงไป แล้วเพิ่มงานของตัวเอง](images/lab3-03d.gif)

```text
$ git pull
remote: Enumerating objects: 9, done.
remote: Counting objects: 100% (9/9), done.
remote: Compressing objects: 100% (3/3), done.
remote: Total 6 (delta 3), reused 6 (delta 3), pack-reused 0 (from 0)
Unpacking objects: 100% (6/6), 632 bytes | 632.00 KiB/s, done.
From https://github.com/OWNER/digit-lab
   cefd48a..933f8a6  main       -> origin/main
Updating cefd48a..933f8a6
Fast-forward
 clean.py      | 1 +
 postcodes.txt | 1 +
 2 files changed, 2 insertions(+)
$ echo '10700 Bangkok Noi' >> postcodes.txt
$ git add postcodes.txt
$ git commit -m "Add Bangkok Noi"
[main f7bd365] Add Bangkok Noi
 1 file changed, 1 insertion(+)
$ git push
Enumerating objects: 5, done.
Counting objects: 100% (5/5), done.
Delta compression using up to 32 threads
Compressing objects: 100% (3/3), done.
Writing objects: 100% (3/3), 301 bytes | 301.00 KiB/s, done.
Total 3 (delta 2), reused 0 (delta 0), pack-reused 0 (from 0)
remote: Resolving deltas: 100% (2/2), completed with 2 local objects.
To https://github.com/OWNER/digit-lab.git
   933f8a6..f7bd365  main -> main
```

**ตรวจผล** commit ที่ผิดอยู่**กลาง history** มีงานที่ถูกต้องของทั้งสองคนต่อท้ายอยู่ 2 commit

## 4. หา commit ที่เป็นสาเหตุ

**สถานการณ์:** มินดึงงานล่าสุดแล้วพบว่าจดหมายไปผิดเขต มี commit ใหม่ 3 ตัวที่ต้องตรวจ

![HEAD ย้ายไปทดสอบที่ commit 13 อ่านผิด 6 ตัว แล้วย้ายไป commit 14 อ่านผิด 56 ตัว ส่วน main ชี้ commit 16 ตลอด](images/lab3-graph4.png)

**ก. มินดึงงานล่าสุด**

```bash
cd /workspace/digit-lab
git pull
```

![LAB 3 ขั้น 4ก มินดึงงานล่าสุด](images/lab3-04a.gif)

```text
$ git pull
remote: Enumerating objects: 5, done.
remote: Counting objects: 100% (5/5), done.
remote: Compressing objects: 100% (1/1), done.
remote: Total 3 (delta 2), reused 3 (delta 2), pack-reused 0 (from 0)
Unpacking objects: 100% (3/3), 281 bytes | 281.00 KiB/s, done.
From https://github.com/OWNER/digit-lab
   933f8a6..f7bd365  main       -> origin/main
Updating 933f8a6..f7bd365
Fast-forward
 postcodes.txt | 1 +
 1 file changed, 1 insertion(+)
```

**ข. ทดลองรัน**

```bash
python reader.py
git log --oneline -5
```

![LAB 3 ขั้น 4ข ทดลองรัน](images/lab3-04b.gif)

```text
$ python reader.py
Letter: 10530 Nong Chok
Wrong: 56 of 540 digits
$ git log --oneline -5
f7bd365 (HEAD -> main, origin/main, origin/HEAD) Add Bangkok Noi
933f8a6 Add Thung Kru
71b141e Keep dark ink only
cefd48a Count areas in check
fb2dd8b Add Bang Na
```

ซองเดิมถูกอ่านเป็น `10530 Nong Chok` และอ่านผิดเพิ่มจาก 6 เป็น **56 ตัว**

**ค. ทดสอบที่ commit ก่อนงานใหม่ทั้งสาม**

`git switch --detach` ย้าย `HEAD` ไปที่ commit เก่า (detached HEAD) โดย `main` อยู่ที่เดิม

```bash
git switch --detach HEAD~3
python reader.py
```

![LAB 3 ขั้น 4ค ทดสอบที่ commit ก่อนงานใหม่ทั้งสาม](images/lab3-04c.gif)

```text
$ git switch --detach HEAD~3
HEAD is now at cefd48a Count areas in check
$ python reader.py
Letter: 10520 Lat Krabang
Wrong: 6 of 540 digits
```

`HEAD~3` คือ `Count areas in check` ยังอ่านถูก ปัญหาจึงเกิดหลังจากนี้

**ง. เลื่อนมาข้างหน้าหนึ่ง commit**

ในขั้น 4ง และ 4จ ให้ใช้รหัสของ `Keep dark ink only` จากผลของ `git log` ในขั้น 4ข บนเครื่องของคุณ แทน `71b141e`

```bash
git switch --detach 71b141e
python reader.py
```

![LAB 3 ขั้น 4ง เลื่อนมาข้างหน้าหนึ่ง commit](images/lab3-04d.gif)

```text
$ git switch --detach 71b141e
Previous HEAD position was cefd48a Count areas in check
HEAD is now at 71b141e Keep dark ink only
$ python reader.py
Letter: 10530 Nong Chok
Wrong: 56 of 540 digits
```

`Keep dark ink only` อ่านผิดทันที จึงเป็น commit ที่เป็นสาเหตุ

**จ. กลับ main แล้วดูว่า commit นั้นแก้อะไร**

```bash
git switch main
git show 71b141e
```

![LAB 3 ขั้น 4จ กลับ main แล้วดูว่า commit นั้นแก้อะไร](images/lab3-04e.gif)

```text
$ git switch main
Previous HEAD position was 71b141e Keep dark ink only
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
$ git show 71b141e
commit 71b141ef303cf22d25d69af59caf9421bfb033ec
Author: Somchai Student <student@example.com>
Date:   Wed Dec 30 09:13:00 2026 +0700

    Keep dark ink only

diff --git a/clean.py b/clean.py
index 3f0f025..f5f8cd3 100644
--- a/clean.py
+++ b/clean.py
@@ -1,2 +1,3 @@
 def clean(X):
+    X = X * (X >= 14)  # keep dark ink only
     return X / 16
```

**ตรวจผล** บรรทัดสีเขียวที่ขึ้นต้นด้วย `+` คือบรรทัดที่เพิ่มเข้ามา ถ้าหน้าจอหยุดที่ `:` ให้กด `q` เพื่อออก

**ทบทวนทฤษฎี** [สไลด์หน้า 17 ขั้น 1–6](../Week04_Git_Slides.html#17)

## 5. ทดลองใช้ git reset แล้วดูผลที่เกิดขึ้น

**สถานการณ์:** ถ้าใช้วิธีของ LAB 2 กับ commit ที่ push แล้ว จะเกิดอะไรขึ้น

![1 หลัง reset: main ในเครื่องอยู่ที่ commit 13 ส่วน origin/main อยู่ที่ commit 16 GitHub จึงปฏิเสธ git push · 2 หลัง reset --hard origin/main: main กลับมาอยู่ที่ commit 16](images/lab3-graph5.png)

**ก. ถอยไปก่อน commit ที่ผิด**

> ⚠️ ก่อนใช้ `--hard` ในขั้น 5ก และ 5ค ให้พิมพ์ `git status` ต้องขึ้น `working tree clean` เพราะการแก้ไขที่ยังไม่ commit จะถูกเขียนทับ

```bash
git reset --hard HEAD~3
python reader.py
tail -2 postcodes.txt
```

![LAB 3 ขั้น 5ก ถอยไปก่อน commit ที่ผิด](images/lab3-05a.gif)

```text
$ git reset --hard HEAD~3
HEAD is now at cefd48a Count areas in check
$ python reader.py
Letter: 10520 Lat Krabang
Wrong: 6 of 540 digits
$ tail -2 postcodes.txt
10300 Dusit
10260 Bang Na
```

จดหมายอ่านถูกแล้ว แต่ `Thung Kru` ของมินและ `Bangkok Noi` ของก้อง**หายไปด้วย**

**ข. ทดลองส่งขึ้น GitHub**

```bash
git push
```

![LAB 3 ขั้น 5ข ทดลองส่งขึ้น GitHub](images/lab3-05b.gif)

```text
$ git push
To https://github.com/OWNER/digit-lab.git
 ! [rejected]        main -> main (non-fast-forward)
error: failed to push some refs to 'https://github.com/OWNER/digit-lab.git'
hint: Updates were rejected because the tip of your current branch is behind
hint: its remote counterpart. If you want to integrate the remote changes,
hint: use 'git pull' before pushing again.
hint: See the 'Note about fast-forwards' in 'git push --help' for details.
```

`git reset` ทำสำเร็จในเครื่อง แต่ GitHub **ปฏิเสธ `git push`** (`rejected`) เพราะ `main` ในเครื่องขาด commit ที่ GitHub มีอยู่ ถ้าบังคับส่ง งานของก้องบน GitHub จะหาย

**ค. กลับไปให้ตรงกับ GitHub**

`origin/main` คือตำแหน่งล่าสุดของ `main` บน GitHub ที่เครื่องเรารู้ นี่คือรูปแบบ `git reset --hard origin/main` จากตารางของ LAB 2

```bash
git reset --hard origin/main
git log --oneline -4
```

![LAB 3 ขั้น 5ค กลับไปให้ตรงกับ GitHub](images/lab3-05c.gif)

```text
$ git reset --hard origin/main
HEAD is now at f7bd365 Add Bangkok Noi
$ git log --oneline -4
f7bd365 (HEAD -> main, origin/main, origin/HEAD) Add Bangkok Noi
933f8a6 Add Thung Kru
71b141e Keep dark ink only
cefd48a Count areas in check
```

**ตรวจผล** ทั้ง 3 commit กลับมาครบ จะใช้วิธีที่ถูกต้องในขั้นถัดไป

**ทบทวนทฤษฎี** [สไลด์หน้า 14 ขั้น 2–4](../Week04_Git_Slides.html#14.2) และ [หน้า 18](../Week04_Git_Slides.html#18)

## 6. ยกเลิกเฉพาะ commit ที่ผิดด้วย git revert

**สถานการณ์:** ต้องการยกเลิก commit 14 โดยเก็บ commit 15 และ 16 ไว้

![ก่อน: main ชี้ commit 16 · หลัง: มี commit 17 ต่อท้าย ซึ่งยกเลิกผลของ commit 14 ส่วน commit 14 ถึง 16 ยังอยู่ครบ](images/lab3-graph6.png)

**ก. เตรียมผลไว้ก่อน ด้วย --no-commit**

ใช้รหัสของ `Keep dark ink only` จากเครื่องของคุณ `--no-commit` เตรียมผลไว้ใน Staging Area โดยยังไม่สร้าง commit

```bash
git revert --no-commit 71b141e
git status
git diff --staged
```

![LAB 3 ขั้น 6ก เตรียมผลไว้ก่อน ด้วย --no-commit](images/lab3-06a.gif)

```text
$ git revert --no-commit 71b141e
$ git status
On branch main
Your branch is up to date with 'origin/main'.

You are currently reverting commit 71b141e.
  (all conflicts fixed: run "git revert --continue")
  (use "git revert --skip" to skip this patch)
  (use "git revert --abort" to cancel the revert operation)

Changes to be committed:
  (use "git restore --staged <file>..." to unstage)
	modified:   clean.py

$ git diff --staged
diff --git a/clean.py b/clean.py
index f5f8cd3..3f0f025 100644
--- a/clean.py
+++ b/clean.py
@@ -1,3 +1,2 @@
 def clean(X):
-    X = X * (X >= 14)  # keep dark ink only
     return X / 16
```

| พื้นที่ | หลัง `git revert --no-commit` |
|---|---|
| Working Directory | `clean.py` กลับเป็นฉบับก่อน commit 14 จึงอ่านถูก |
| Staging Area | การแก้ไขรอ commit อยู่ |
| history | ไม่เปลี่ยน `main` ยังอยู่ที่ commit 16 |

**ข. ทดสอบผล แล้วยกเลิกการเตรียม**

```bash
python reader.py
git log --oneline -1
git revert --abort
git status
```

![LAB 3 ขั้น 6ข ทดสอบผล แล้วยกเลิกการเตรียม](images/lab3-06b.gif)

```text
$ python reader.py
Letter: 10520 Lat Krabang
Wrong: 6 of 540 digits
$ git log --oneline -1
f7bd365 (HEAD -> main, origin/main, origin/HEAD) Add Bangkok Noi
$ git revert --abort
$ git status
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

อ่านได้ `10520` แล้ว และ `HEAD` ยังอยู่ที่ commit 16 เมื่อพอใจกับผล ปกติใช้ `git commit` เพื่อบันทึกได้ทันที แต่ในแล็บนี้ให้ยกเลิกด้วย `git revert --abort` ก่อน เพราะขั้น 6ค จะฝึก `git revert` แบบที่ Git สร้าง commit ให้ทันที

**ค. ใช้ git revert**

Git จะเปิดหน้าจอ nano ให้ดูข้อความ commit ที่เตรียมไว้

```bash
git revert 71b141e
```

![LAB 3 ขั้น 6ค ใช้ git revert](images/lab3-06c.gif)

**ง. กด Ctrl+X เพื่อใช้ข้อความนี้**

![LAB 3 ขั้น 6ง กด Ctrl+X เพื่อใช้ข้อความนี้](images/lab3-06d.gif)

```text
[main bacf066] Revert "Keep dark ink only"
 1 file changed, 1 deletion(-)
```

ได้ commit ใหม่ชื่อ `Revert "Keep dark ink only"`

**จ. ตรวจทั้งผลและงานของผู้ร่วมงาน**

```bash
python reader.py
tail -2 postcodes.txt
git log --oneline -5
```

![LAB 3 ขั้น 6จ ตรวจทั้งผลและงานของผู้ร่วมงาน](images/lab3-06e.gif)

```text
$ python reader.py
Letter: 10520 Lat Krabang
Wrong: 6 of 540 digits
$ tail -2 postcodes.txt
10140 Thung Kru
10700 Bangkok Noi
$ git log --oneline -5
bacf066 (HEAD -> main) Revert "Keep dark ink only"
f7bd365 (origin/main, origin/HEAD) Add Bangkok Noi
933f8a6 Add Thung Kru
71b141e Keep dark ink only
cefd48a Count areas in check
```

จดหมายกลับไปลาดกระบัง งานของมินและก้องยังอยู่ครบ และ commit ที่ผิดยังอยู่ใน history

**ฉ. ส่งให้ทีม**

```bash
git push
```

![LAB 3 ขั้น 6ฉ ส่งให้ทีม](images/lab3-06f.gif)

```text
$ git push
Enumerating objects: 5, done.
Counting objects: 100% (5/5), done.
Delta compression using up to 32 threads
Compressing objects: 100% (2/2), done.
Writing objects: 100% (3/3), 345 bytes | 345.00 KiB/s, done.
Total 3 (delta 1), reused 1 (delta 0), pack-reused 0 (from 0)
remote: Resolving deltas: 100% (1/1), completed with 1 local object.
To https://github.com/OWNER/digit-lab.git
   f7bd365..bacf066  main -> main
```

**ช. ก้องดึงไปแล้วทดลองรัน**

```bash
cd /workspace/kong/digit-lab
git pull
python reader.py
```

![LAB 3 ขั้น 6ช ก้องดึงไปแล้วทดลองรัน](images/lab3-06g.gif)

```text
$ git pull
remote: Enumerating objects: 5, done.
remote: Counting objects: 100% (5/5), done.
remote: Compressing objects: 100% (1/1), done.
remote: Total 3 (delta 1), reused 3 (delta 1), pack-reused 0 (from 0)
Unpacking objects: 100% (3/3), 325 bytes | 325.00 KiB/s, done.
From https://github.com/OWNER/digit-lab
   f7bd365..bacf066  main       -> origin/main
Updating f7bd365..bacf066
Fast-forward
 clean.py | 1 -
 1 file changed, 1 deletion(-)
$ python reader.py
Letter: 10520 Lat Krabang
Wrong: 6 of 540 digits
```

**ตรวจผล** คราวนี้ `git push` และ `git pull` ผ่านตามปกติ ก้องไม่ต้องทำอะไรเป็นพิเศษ

**ทบทวนทฤษฎี** [สไลด์หน้า 17 ขั้น 7–9](../Week04_Git_Slides.html#17.7) และ [หน้า 19 ขั้น 5–8](../Week04_Git_Slides.html#19.5)

## 7. แก้ conflict ขณะใช้ git revert

**สถานการณ์:** มินต้องการยกเลิกบรรทัด `Area names` ใน README ซึ่งเพิ่มไว้ตั้งแต่ LAB 1 แต่หลังจากนั้นมีบรรทัดใหม่ต่อท้ายติดกัน

**ก. ยกเลิก commit เก่าที่มีการแก้ไขต่อแล้ว**

ให้หารหัสของ `Explain postcodes file` จากผลของ `git log` บนเครื่องของคุณ แล้วใช้แทน `a0b5544` ทั้งในขั้น 7ก และ 7ค

```bash
cd /workspace/digit-lab
git log --oneline
git revert a0b5544
```

![LAB 3 ขั้น 7ก ยกเลิก commit เก่าที่มีการแก้ไขต่อแล้ว](images/lab3-07a.gif)

```text
$ git log --oneline
bacf066 (HEAD -> main, origin/main, origin/HEAD) Revert "Keep dark ink only"
f7bd365 Add Bangkok Noi
933f8a6 Add Thung Kru
71b141e Keep dark ink only
cefd48a Count areas in check
fb2dd8b Add Bang Na
35a5f36 Add three more areas
68884da Add postcode check
22034dd Add Phaya Thai
a0b5544 Explain postcodes file
ce1bbec Add Khlong Toei
e39464d Explain how to run
5687d52 Add Bang Rak
fb272e4 Add README
e2c0658 Scale pixels to 0-1
2be8021 Read postcode from a letter
c52faaa Add digit reader
$ git revert a0b5544
Auto-merging README.md
CONFLICT (content): Merge conflict in README.md
error: could not revert a0b5544... Explain postcodes file
hint: After resolving the conflicts, mark them with
hint: "git add/rm <pathspec>", then run
hint: "git revert --continue".
hint: You can instead skip this commit with "git revert --skip".
hint: To abort and get back to the state before "git revert",
hint: run "git revert --abort".
hint: Disable this message with "git config set advice.mergeConflict false"
```

`CONFLICT` แปลว่า Git ตัดสินไม่ได้ว่าจะเก็บบรรทัดใด จึงหยุดรอ

**ข. ยังไม่พร้อม ให้ยกเลิกก่อน**

```bash
git revert --abort
git status
```

![LAB 3 ขั้น 7ข ยังไม่พร้อม ให้ยกเลิกก่อน](images/lab3-07b.gif)

```text
$ git revert --abort
$ git status
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

ทุกอย่างกลับไปเหมือนก่อนใช้คำสั่ง

**ค. เริ่มใหม่ แล้วอ่านไฟล์**

```bash
git revert a0b5544
cat README.md
```

![LAB 3 ขั้น 7ค เริ่มใหม่ แล้วอ่านไฟล์](images/lab3-07c.gif)

```text
$ git revert a0b5544
Auto-merging README.md
CONFLICT (content): Merge conflict in README.md
error: could not revert a0b5544... Explain postcodes file
hint: After resolving the conflicts, mark them with
hint: "git add/rm <pathspec>", then run
hint: "git revert --continue".
hint: You can instead skip this commit with "git revert --skip".
hint: To abort and get back to the state before "git revert",
hint: run "git revert --abort".
hint: Disable this message with "git config set advice.mergeConflict false"
$ cat README.md
# Digit reader
Run: python reader.py
<<<<<<< HEAD
Area names: postcodes.txt
Check codes: python check.py
=======
>>>>>>> parent of a0b5544 (Explain postcodes file)
```

ส่วนบนคือไฟล์ปัจจุบัน ส่วนล่างว่าง เพราะก่อนมี commit นั้นยังไม่มีบรรทัดเหล่านี้ ต้องการลบเฉพาะ `Area names` และ**เก็บ** `Check codes` ไว้

**ง. แก้ไฟล์ให้ถูก แล้วดำเนินการต่อ**

```bash
cat > README.md <<'EOF'
# Digit reader
Run: python reader.py
Check codes: python check.py
EOF
git add README.md
git revert --continue
```

![LAB 3 ขั้น 7ง แก้ไฟล์ให้ถูก แล้วดำเนินการต่อ](images/lab3-07d.gif)

**จ. กด Ctrl+X เพื่อใช้ข้อความนี้**

![LAB 3 ขั้น 7จ กด Ctrl+X เพื่อใช้ข้อความนี้](images/lab3-07e.gif)

```text
[main b03bc09] Revert "Explain postcodes file"
 1 file changed, 1 deletion(-)
```

**ตรวจผล** ได้ commit 18 ต่างจาก merge ใน Week 03 ที่จบด้วย `git commit` ตรงที่ revert จบด้วย `git revert --continue`

**ทบทวนทฤษฎี** [สไลด์หน้า 20](../Week04_Git_Slides.html#20)

## 8. นำงานที่ยกเลิกแล้วกลับมาปรับ

**สถานการณ์:** ความคิดเรื่องตัดหมึกจางไม่ได้ผิดทั้งหมด เพียงแต่ตัดมากเกินไป มินจึงนำงานเดิมกลับมาปรับค่าใหม่

![commit 14 ถึง 20: commit 17 ยกเลิก commit 14 · commit 19 Reapply ยกเลิก commit 17 งานของ commit 14 จึงกลับมา · commit 20 ปรับค่าใหม่](images/lab3-graph8.png)

**ก. ใช้ git revert กับ commit ของ Revert**

ใช้รหัสของ commit ที่ชื่อ `Revert "Keep dark ink only"`

```bash
git revert bacf066
```

![LAB 3 ขั้น 8ก ใช้ git revert กับ commit ของ Revert](images/lab3-08a.gif)

**ข. กด Ctrl+X เพื่อใช้ข้อความนี้**

![LAB 3 ขั้น 8ข กด Ctrl+X เพื่อใช้ข้อความนี้](images/lab3-08b.gif)

```text
[main ddd3583] Reapply "Keep dark ink only"
 1 file changed, 1 insertion(+)
```

Git ตั้งชื่อให้ว่า `Reapply` แปลว่านำกลับมาใช้อีกครั้ง

**ค. ปรับค่าให้พอดี แล้วรันก่อน commit**

คราวนี้ตัดเฉพาะจุดที่จางมาก คือเข้มไม่ถึง 2

```bash
cat > clean.py <<'EOF'
def clean(X):
    X = X * (X >= 2)  # drop only very light ink
    return X / 16
EOF
python reader.py
```

![LAB 3 ขั้น 8ค ปรับค่าให้พอดี แล้วรันก่อน commit](images/lab3-08c.gif)

```text
$ cat > clean.py <<'EOF' ...
$ python reader.py
Letter: 10520 Lat Krabang
Wrong: 5 of 540 digits
```

อ่านรหัสบนซองถูกต้อง และอ่านตัวเลขทดสอบผิดเหลือ **5 ตัว** ดีกว่าตอนเริ่มบทที่ผิด 6 ตัว

**ง. commit แล้วดู history**

```bash
git add clean.py
git commit -m "Drop only very light ink"
git log --oneline -7
```

![LAB 3 ขั้น 8ง commit แล้วดู history](images/lab3-08d.gif)

```text
$ git add clean.py
$ git commit -m "Drop only very light ink"
[main 880d680] Drop only very light ink
 1 file changed, 1 insertion(+), 1 deletion(-)
$ git log --oneline -7
880d680 (HEAD -> main) Drop only very light ink
ddd3583 Reapply "Keep dark ink only"
b03bc09 Revert "Explain postcodes file"
bacf066 (origin/main, origin/HEAD) Revert "Keep dark ink only"
f7bd365 Add Bangkok Noi
933f8a6 Add Thung Kru
71b141e Keep dark ink only
```

**จ. ส่งให้ทีม**

```bash
git push
```

![LAB 3 ขั้น 8จ ส่งให้ทีม](images/lab3-08e.gif)

```text
$ git push
Enumerating objects: 12, done.
Counting objects: 100% (12/12), done.
Delta compression using up to 32 threads
Compressing objects: 100% (9/9), done.
Writing objects: 100% (9/9), 1.05 KiB | 1.05 MiB/s, done.
Total 9 (delta 3), reused 0 (delta 0), pack-reused 0 (from 0)
remote: Resolving deltas: 100% (3/3), completed with 1 local object.
To https://github.com/OWNER/digit-lab.git
   bacf066..880d680  main -> main
```

**ตรวจผล** history แสดงได้ครบว่าเคยลองอะไร ยกเลิกเมื่อใด และแก้อย่างไร

**ทบทวนทฤษฎี** [สไลด์หน้า 19 ขั้น 1–4](../Week04_Git_Slides.html#19)

## สรุป

- หา commit ที่เป็นสาเหตุ → `git switch --detach` ไปทดสอบทีละ commit แล้วดูด้วย `git show`
- commit ที่ push แล้ว → `git revert` ไม่ใช่ `git reset`
- ต้องการตรวจผลก่อน → `git revert --no-commit` แล้ว `git commit` หรือ `git revert --abort`
- revert แล้วเกิด conflict → แก้ไฟล์ → `git add` → `git revert --continue`
- ต้องการงานที่ยกเลิกแล้วกลับมา → `git revert` กับ commit ของ Revert

[LAB 4 · กำหนด version ด้วย git tag →](../03_LAB4/README.md)
