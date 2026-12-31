# LAB 3 · ย้อนงานที่ส่งให้ทีมแล้วด้วย git revert

[← LAB 2](../01_LAB2/README.md) · [Week 04](../README.md) · [LAB 4 →](../03_LAB4/README.md)

## วัตถุประสงค์

มินส่งงานขึ้น GitHub แล้วก้องดึงไปทำต่อ ต่อมาพบว่าจดหมายของ**ลาดกระบัง (10520)** ถูกส่งไป**หนองจอก (10530)** มี commit หนึ่งทำให้โปรแกรมอ่านผิด แต่จะลบทิ้งแบบ LAB 2 ไม่ได้ เพราะก้องมี commit นั้นในเครื่องแล้ว จึงต้องใช้ `git revert`

![จดหมายจ่าหน้า 10520 ไปอยู่ใต้ป้าย 10530 มินกับก้องช่วยกันหาสาเหตุ](images/lab3-scene.png)

เมื่อจบแล็บ ผู้เรียนจะสามารถ

1. หา commit ที่ทำให้งานพัง โดยย้อนไปรันทีละรุ่น
2. อธิบายได้ว่าทำไมงานที่ push แล้วไม่ควรใช้ `git reset`
3. ย้อนเฉพาะ commit ที่ผิดด้วย `git revert` โดยงานของเพื่อนไม่หาย
4. แก้ `git revert` ที่ติด conflict และเอางานที่ย้อนไปแล้วกลับมาได้

## ทฤษฎีที่ใช้ในแล็บนี้

`git revert รหัส` สร้าง **commit ใหม่**ที่ทำตรงข้ามกับ commit นั้น บรรทัดที่เคยเพิ่มจะถูกลบ บรรทัดที่เคยลบจะกลับมา commit เดิมยังอยู่ในประวัติ

| | `git reset` | `git revert` |
|---|---|---|
| ประวัติเดิม | commit หลุดออกไป | อยู่ครบ และมี commit เพิ่มหนึ่งตัว |
| เลือกย้อนเฉพาะ commit กลางประวัติ | ไม่ได้ ต้องถอยทั้งหมดที่อยู่หลังมันด้วย | ได้ |
| push ต่อได้เลยไหม | ถูกปฏิเสธ ถ้าเคย push ไปแล้ว | ได้ |
| ใช้กับ | งานในเครื่องที่ยังไม่ได้ push | งานที่ส่งให้ทีมแล้ว |

ถ้ามี commit ทีหลังแก้บรรทัดเดียวกันหรือบรรทัดติดกัน `git revert` จะหยุดรอแบบเดียวกับ conflict ใน Week 03 ต่างกันแค่ตอนจบ คือใช้ `git revert --continue` หรือยกเลิกด้วย `git revert --abort`

## ภาพรวมของแล็บ

![ภาพรวม LAB 3 แบ่งเป็น 5 ส่วน: 1 เริ่มแล็บ · 2 ส่งงานให้ทีม · 3 หา commit ที่พัง · 4 ย้อนด้วย revert · 5 ตรวจผล](images/lab3-overview.png)

ภาพแบ่งงานเป็น 5 ส่วน ให้เดินตามถนนตามเลข 1–5 คู่มือนี้แบ่งงานในภาพเป็น 8 ขั้น

| ส่วนในภาพ | ทำอะไร | ทำในขั้น |
|---|---|---|
| 1 · เริ่มแล็บ | ล็อกอินผ่าน SSH แล้วสร้าง repository บน GitHub | เริ่มแล็บ, 1 |
| 2 · ส่งงานให้ทีม | มินส่งงาน ก้องโคลนและทำต่อ | 2–3 |
| 3 · หา commit ที่พัง | จดหมายไปผิดเขต ย้อนไปรันทีละรุ่น | 4 |
| 4 · ย้อนด้วย revert | ลอง `reset` แล้วถูกปฏิเสธ จึงใช้ `revert` และแก้ conflict | 5–7 |
| 5 · ตรวจผล | เอางานเดิมกลับมาแก้ อ่านผิดเหลือ 5 ตัว | 8 |

> ⚠️ `OWNER` ในคำสั่งและภาพเป็นชื่อสมมติ ให้เปลี่ยนเป็นชื่อบัญชี GitHub ของคุณ

ในแล็บนี้คุณเล่นเป็นทั้งสองคน โดยแยกโฟลเดอร์กัน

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
3. Add README ต้องเป็น **Off** เพราะเรามีประวัติในเครื่องแล้ว

แล้วกด **Create repository**

**เตรียม PAT:** ใช้ token จาก [Week 02 LAB 2](../../week02/01_LAB2/README.md#pat) ได้ ถ้าเป็นแบบ Fine-grained ให้เพิ่ม `digit-lab` และตั้ง **Contents: Read and write**

## 2. ส่ง main ขึ้น GitHub แล้วให้ก้องโคลน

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

ในภาพไม่มีสองบรรทัดที่ถามนี้ เพราะเครื่องที่บันทึกจำการล็อกอินไว้แล้ว ส่วนเครื่องของคุณ Git จะถามทุกครั้งที่ `push`, `pull` หรือ `clone` repository นี้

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

## 3. งานที่ผิดถูกส่งให้ทีม

**ก. มินปรับภาพให้เหลือแต่หมึกเข้ม**

มินคิดว่าหมึกจาง ๆ เป็นรอยเปื้อน จึงตัดทิ้งทุกจุดที่เข้มไม่ถึง 14 (จุดเข้มที่สุดคือ 16) แล้ว commit โดย**ไม่ได้ลองรัน**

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

ตอนนี้ commit ที่ผิดอยู่**กลางประวัติ** มีงานดีของทั้งสองคนต่อท้ายอยู่ 2 commit

## 4. หา commit ที่ทำให้พัง

**ก. มินดึงงานล่าสุดแล้วลองรัน**

```bash
cd /workspace/digit-lab
git pull
```

![LAB 3 ขั้น 4ก มินดึงงานล่าสุดแล้วลองรัน](images/lab3-04a.gif)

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

**ข. จดหมายไปผิดเขต**

```bash
python reader.py
git log --oneline -5
```

![LAB 3 ขั้น 4ข จดหมายไปผิดเขต](images/lab3-04b.gif)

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

ซองเดิมถูกอ่านเป็น `10530 Nong Chok` และอ่านผิดเพิ่มจาก 6 เป็น **56 ตัว** มี 3 commit ใหม่ที่ต้องสงสัย

**ค. ย้อนไปรันรุ่นก่อนงานใหม่ทั้งสาม**

ใช้ detached HEAD ไปดูรุ่นเก่า โดย `main` ไม่ขยับ

```bash
git switch --detach HEAD~3
python reader.py
```

![LAB 3 ขั้น 4ค ย้อนไปรันรุ่นก่อนงานใหม่ทั้งสาม](images/lab3-04c.gif)

```text
$ git switch --detach HEAD~3
HEAD is now at cefd48a Count areas in check
$ python reader.py
Letter: 10520 Lat Krabang
Wrong: 6 of 540 digits
```

`HEAD~3` คือ `Count areas in check` ยังอ่านถูก ปัญหาจึงเกิดหลังจากนี้

**ง. ขยับมาข้างหน้าหนึ่ง commit**

```bash
git switch --detach 71b141e
python reader.py
```

![LAB 3 ขั้น 4ง ขยับมาข้างหน้าหนึ่ง commit](images/lab3-04d.gif)

```text
$ git switch --detach 71b141e
Previous HEAD position was cefd48a Count areas in check
HEAD is now at 71b141e Keep dark ink only
$ python reader.py
Letter: 10530 Nong Chok
Wrong: 56 of 540 digits
```

รุ่น `Keep dark ink only` อ่านผิดทันที จึงเจอตัวการแล้ว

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

บรรทัดสีเขียวที่ขึ้นต้นด้วย `+` คือบรรทัดที่เพิ่มเข้ามา ถ้าหน้าจอหยุดที่ `:` ให้กด `q` เพื่อออก

## 5. ลองใช้ reset แล้วดูว่าเกิดอะไร

**ก. ถอยไปก่อน commit ที่ผิด**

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

**ข. ลองส่งขึ้น GitHub**

```bash
git push
```

![LAB 3 ขั้น 5ข ลองส่งขึ้น GitHub](images/lab3-05b.gif)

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

GitHub ปฏิเสธ (`rejected`) เพราะประวัติของเราสั้นกว่าที่ทีมมีอยู่ ถ้าบังคับส่ง งานของก้องบน GitHub จะหาย

**ค. กลับไปให้ตรงกับ GitHub**

`origin/main` คือตำแหน่งล่าสุดของ `main` บน GitHub ที่เครื่องเรารู้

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

ทั้ง 3 commit กลับมาครบ เราจะใช้วิธีที่ถูกในขั้นถัดไป

## 6. ย้อนเฉพาะ commit ที่ผิดด้วย git revert

**ก. สั่ง revert**

ใช้รหัสของ `Keep dark ink only` จากเครื่องของคุณ Git จะเปิดหน้าจอ nano ให้ดูข้อความ commit ที่เตรียมไว้

```bash
git revert 71b141e
```

![LAB 3 ขั้น 6ก สั่ง revert](images/lab3-06a.gif)

**ข. กด Ctrl+X เพื่อใช้ข้อความนี้**

![LAB 3 ขั้น 6ข กด Ctrl+X เพื่อใช้ข้อความนี้](images/lab3-06b.gif)

```text
[main bacf066] Revert "Keep dark ink only"
 1 file changed, 1 deletion(-)
```

ได้ commit ใหม่ชื่อ `Revert "Keep dark ink only"`

**ค. ตรวจทั้งผลและงานของเพื่อน**

```bash
python reader.py
tail -2 postcodes.txt
git log --oneline -5
```

![LAB 3 ขั้น 6ค ตรวจทั้งผลและงานของเพื่อน](images/lab3-06c.gif)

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

จดหมายกลับไปลาดกระบัง งานของมินและก้องยังอยู่ครบ และ commit ที่ผิดยังเห็นในประวัติว่าเคยเกิดขึ้น

**ง. ส่งให้ทีม**

```bash
git push
```

![LAB 3 ขั้น 6ง ส่งให้ทีม](images/lab3-06d.gif)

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

**จ. ก้องดึงไปแล้วลองรัน**

```bash
cd /workspace/kong/digit-lab
git pull
python reader.py
```

![LAB 3 ขั้น 6จ ก้องดึงไปแล้วลองรัน](images/lab3-06e.gif)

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

คราวนี้ push และ pull ผ่านตามปกติ ก้องไม่ต้องทำอะไรเป็นพิเศษ

## 7. revert แล้วติด conflict

**ก. ย้อน commit เก่าที่มีคนแก้ต่อแล้ว**

มินอยากถอนบรรทัด `Area names` ใน README ซึ่งเพิ่มไว้ตั้งแต่ LAB 1 แต่หลังจากนั้นมีบรรทัดใหม่ต่อท้ายติดกัน

```bash
cd /workspace/digit-lab
git revert a0b5544
```

![LAB 3 ขั้น 7ก ย้อน commit เก่าที่มีคนแก้ต่อแล้ว](images/lab3-07a.gif)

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
```

`CONFLICT` แปลว่า Git ไม่แน่ใจว่าจะเก็บบรรทัดไหน จึงหยุดรอ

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

ทุกอย่างกลับไปเหมือนก่อนสั่ง

**ค. ลองใหม่ แล้วอ่านไฟล์**

```bash
git revert a0b5544
cat README.md
```

![LAB 3 ขั้น 7ค ลองใหม่ แล้วอ่านไฟล์](images/lab3-07c.gif)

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

ส่วนบนคือไฟล์ปัจจุบัน ส่วนล่างว่าง เพราะก่อนมี commit นั้นยังไม่มีบรรทัดเหล่านี้ เราต้องการลบแค่ `Area names` และ**เก็บ** `Check codes` ไว้

**ง. แก้ไฟล์ให้ถูก แล้วบอก Git**

```bash
cat > README.md <<'EOF'
# Digit reader
Run: python reader.py
Check codes: python check.py
EOF
git add README.md
git revert --continue
```

![LAB 3 ขั้น 7ง แก้ไฟล์ให้ถูก แล้วบอก Git](images/lab3-07d.gif)

**จ. กด Ctrl+X เพื่อใช้ข้อความนี้**

![LAB 3 ขั้น 7จ กด Ctrl+X เพื่อใช้ข้อความนี้](images/lab3-07e.gif)

```text
[main b03bc09] Revert "Explain postcodes file"
 1 file changed, 1 deletion(-)
```

ต่างจาก merge ใน Week 03 ที่จบด้วย `git commit` ตรงที่ revert จบด้วย `git revert --continue`

## 8. เอางานที่ย้อนไปแล้วกลับมาแก้

**ก. revert ตัว revert**

ความคิดเรื่องตัดหมึกจางไม่ได้ผิดทั้งหมด แค่ตัดมากไป มินเอางานเดิมกลับมาโดยย้อน commit ที่ชื่อ `Revert "Keep dark ink only"`

```bash
git revert bacf066
```

![LAB 3 ขั้น 8ก revert ตัว revert](images/lab3-08a.gif)

**ข. กด Ctrl+X เพื่อใช้ข้อความนี้**

![LAB 3 ขั้น 8ข กด Ctrl+X เพื่อใช้ข้อความนี้](images/lab3-08b.gif)

```text
[main ddd3583] Reapply "Keep dark ink only"
 1 file changed, 1 insertion(+)
```

Git ตั้งชื่อให้ว่า `Reapply` แปลว่านำกลับมาใช้อีกครั้ง

**ค. แก้ค่าให้พอดี แล้วรันก่อน commit**

คราวนี้ตัดเฉพาะจุดที่จางมาก คือเข้มไม่ถึง 2

```bash
cat > clean.py <<'EOF'
def clean(X):
    X = X * (X >= 2)  # drop only very light ink
    return X / 16
EOF
python reader.py
```

![LAB 3 ขั้น 8ค แก้ค่าให้พอดี แล้วรันก่อน commit](images/lab3-08c.gif)

```text
$ cat > clean.py <<'EOF' ...
$ python reader.py
Letter: 10520 Lat Krabang
Wrong: 5 of 540 digits
```

อ่านถูกและผิดเหลือ **5 ตัว** ดีกว่ารุ่นแรกที่ผิด 6 ตัว

**ง. commit แล้วดูประวัติ**

```bash
git add clean.py
git commit -m "Drop only very light ink"
git log --oneline -7
```

![LAB 3 ขั้น 8ง commit แล้วดูประวัติ](images/lab3-08d.gif)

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

**ตรวจผล** ประวัติเล่าเรื่องได้ครบ ว่าเคยลองอะไร ย้อนเมื่อไร และแก้อย่างไร

## สรุป

- หา commit ที่พัง → `git switch --detach` ไปรันทีละรุ่น แล้วดูด้วย `git show`
- งานที่ push แล้ว → `git revert` ไม่ใช่ `git reset`
- revert แล้วติด conflict → แก้ไฟล์ → `git add` → `git revert --continue` หรือถอยด้วย `--abort`
- อยากได้งานที่ย้อนไปกลับมา → revert ตัว revert

[LAB 4 · ตั้งชื่อรุ่นด้วย git tag →](../03_LAB4/README.md)
