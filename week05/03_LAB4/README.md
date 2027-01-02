# LAB 4 · ข้อมูลรอบที่สองมาถึง

[← LAB 3](../02_LAB3/README.md) · [Week 05](../README.md) · [LAB 5 →](../../week06/00_LAB5/README.md)

## วัตถุประสงค์

ไปรษณีย์ส่งข้อมูลมาเพิ่ม มินต้องออกรุ่นใหม่โดยรุ่นเก่าไม่หาย ส่วนก้องต้องรับรุ่นใหม่ และย้อนกลับไปดูรุ่นเก่าได้

เมื่อจบแล็บ ผู้เรียนจะสามารถ

1. ออกรุ่นใหม่ของข้อมูลด้วย `dvc add` แล้ว commit กับตั้ง tag
2. อ่านข้อความของ DVC แล้วบอกได้ว่าใครลืมส่งอะไร
3. ย้อนข้อมูลไปรุ่นเก่าด้วย `git switch` ตามด้วย `dvc checkout`

![ชั้นเก็บของมีกระเป๋าสองใบของรุ่น data-v1 และ data-v2 มินเปิดสมุดที่มีบัตรสองใบ](../assets/two-versions.jpg)

**กฎของการย้อนรุ่น** Git พลิกบัตรไปรุ่นที่ต้องการก่อน แล้ว DVC จึงหยิบข้อมูลที่ตรงกับบัตรตามมา

## เริ่มแล็บ · ล็อกอินเข้า devtools

```powershell
ssh -p 2222 root@localhost
```

ใส่รหัสผ่าน `passwd` แล็บนี้สลับบทบาทระหว่าง**มิน**กับ**ก้อง**

## 1. มินออกรุ่นใหม่

**ก. รับข้อมูลรอบที่ 2**

```bash
cd /workspace/digit8-lab/min
python ../inbox.py 2
dvc status
```

![LAB 4 ขั้น 1ก รับข้อมูลรอบที่ 2](images/lab4-01a.gif)

```text
$ python ../inbox.py 2
round 2: 1306 train images (8 of digit 8), 360 test images
$ dvc status
raw.csv.dvc:
	changed outs:
		modified:           raw.csv
```

ภาพฝึกเพิ่มจาก 500 เป็น 1,306 ภาพ และ DVC เห็นว่าข้อมูลไม่ตรงกับบัตรแล้ว

**ข. ฝากรุ่นใหม่ แล้วดูว่าบัตรเปลี่ยนอย่างไร**

```bash
dvc add raw.csv
git diff
```

![LAB 4 ขั้น 1ข ฝากรุ่นใหม่ แล้วดูว่าบัตรเปลี่ยนอย่างไร](images/lab4-01b.gif)

```text
$ dvc add raw.csv

To track the changes with git, run:

        git add raw.csv.dvc

To enable auto staging, run:

        dvc config core.autostage true
$ git diff
diff --git a/raw.csv.dvc b/raw.csv.dvc
index 5e9ceee..b5d4c6a 100644
--- a/raw.csv.dvc
+++ b/raw.csv.dvc
@@ -1,5 +1,5 @@
 outs:
-- md5: f720b6420816a3e284e2e3bd48a71464
-  size: 135212
+- md5: 53e972e16b095c35e09b703f9ca58d41
+  size: 262401
   hash: md5
   path: raw.csv
```

ในบัตรเปลี่ยนแค่ `md5` กับ `size` การเปลี่ยนข้อมูลทั้งไฟล์จึงกลายเป็นการแก้สองบรรทัดที่ Git อ่านได้

**ค. บันทึกและตั้งชื่อรุ่น แล้วส่งให้ทีม**

```bash
git commit -q -a -m "Data round 2"
git tag data-v2
git push origin main --tags
```

![LAB 4 ขั้น 1ค บันทึกและตั้งชื่อรุ่น แล้วส่งให้ทีม](images/lab4-01c.gif)

```text
$ git commit -q -a -m "Data round 2"
$ git tag data-v2
$ git push origin main --tags
Enumerating objects: 5, done.
Counting objects: 100% (5/5), done.
Delta compression using up to 32 threads
Compressing objects: 100% (3/3), done.
Writing objects: 100% (3/3), 337 bytes | 337.00 KiB/s, done.
Total 3 (delta 1), reused 0 (delta 0), pack-reused 0 (from 0)
To dev2:/srv/git/digit8.git
   b3b4595..911c65c  main -> main
 * [new tag]         data-v2 -> data-v2
```

## 2. ก้องรับรุ่นใหม่

**ก. รับโค้ด แล้วรับข้อมูล**

ตอนนี้**คุณคือก้อง** ลองทายก่อนว่าจะได้ข้อมูลรอบที่ 2 ไหม

```bash
cd /workspace/digit8-lab/kong
git pull -q
dvc pull
```

![LAB 4 ขั้น 2ก รับโค้ด แล้วรับข้อมูล](images/lab4-02a.gif)

```text
$ git pull -q
$ dvc pull
WARNING: Some of the cache files do not exist neither locally nor on remote. Missing cache files:
md5: 53e972e16b095c35e09b703f9ca58d41
Everything is up to date.
ERROR: failed to pull data from the cloud - Checkout failed for following targets:
raw.csv
Is your cache up to date?
<https://error.dvc.org/missing-files>
```

ไม่ได้ ให้อ่านบรรทัด `WARNING` ข้อมูลรหัส `53e972…` **ไม่มีทั้งในเครื่องนี้และบน `dev2`** แปลว่ามินส่งบัตรมาแล้ว แต่ยังไม่ได้ส่งของ บรรทัด `Everything is up to date.` ที่ขึ้นมาด้วยไม่ได้แปลว่าสำเร็จ ให้ดู `ERROR` เป็นหลัก

**ข. ตอนนี้ก้องเหลืออะไร**

```bash
ls
find .dvc/cache -type f
```

![LAB 4 ขั้น 2ข ตอนนี้ก้องเหลืออะไร](images/lab4-02b.gif)

```text
$ ls
raw.csv.dvc
$ find .dvc/cache -type f
.dvc/cache/files/md5/f7/20b6420816a3e284e2e3bd48a71464
```

`raw.csv` หายไปจากโฟลเดอร์ เพราะ DVC เก็บรุ่นเก่าออกก่อนวางรุ่นใหม่ **ไม่ต้องตกใจ** ข้อมูลรอบที่ 1 ยังอยู่ในห้องเก็บของ (`f720b6…`)

## 3. มินส่งของที่ลืม

```bash
cd /workspace/digit8-lab/min
dvc status -c
dvc push
```

![LAB 4 ขั้น 3 มินส่งของที่ลืม](images/lab4-03a.gif)

```text
$ dvc status -c
	new:                raw.csv
$ dvc push
1 file pushed
```

`dvc status -c` ตอบทันทีว่ารุ่นที่เปิดอยู่ยังขาดอะไร **ก่อนบอกเพื่อนว่าส่งแล้ว ให้สั่งคำสั่งนี้ทุกครั้ง**

## 4. ก้องรับอีกครั้ง แล้วย้อนไปรุ่นเก่า

**ก. รับข้อมูล**

```bash
cd /workspace/digit8-lab/kong
dvc pull
wc -l raw.csv
```

![LAB 4 ขั้น 4ก รับข้อมูล](images/lab4-04a.gif)

```text
$ dvc pull
A       raw.csv
1 file fetched and 1 file added
$ wc -l raw.csv
1667 raw.csv
```

ได้ 1,667 บรรทัด คือรุ่น `data-v2`

**ข. ให้ Git ย้อนไป data-v1**

`--detach` คือย้อนไปดูโดยไม่เลื่อน branch แบบที่ใช้ใน Week 04 ลองทายก่อนว่าไฟล์จะเหลือกี่บรรทัด

```bash
git switch --detach data-v1
wc -l raw.csv
dvc status
```

![LAB 4 ขั้น 4ข ให้ Git ย้อนไป data-v1](images/lab4-04b.gif)

```text
$ git switch --detach data-v1
HEAD is now at b3b4595 Add remote storage
$ wc -l raw.csv
1667 raw.csv
$ dvc status
raw.csv.dvc:
	changed outs:
		modified:           raw.csv
```

ยัง 1,667 บรรทัดเท่าเดิม Git พลิกแค่บัตร ตัวข้อมูลยังเป็นของรุ่นใหม่ และ `dvc status` บอกว่าไม่ตรงกัน

**ค. ให้ DVC หยิบข้อมูลตามบัตร**

```bash
dvc checkout
wc -l raw.csv
```

![LAB 4 ขั้น 4ค ให้ DVC หยิบข้อมูลตามบัตร](images/lab4-04c.gif)

```text
$ dvc checkout
M       raw.csv
$ wc -l raw.csv
861 raw.csv
```

เหลือ 861 บรรทัด ตรงกับรอบที่ 1 โดยไม่ต้องต่อ `dev2` เพราะก้องเคยรับรุ่นนี้มาแล้ว

**ง. กลับมารุ่นปัจจุบัน**

ขากลับก็ต้องสั่งสองคำสั่งเหมือนกัน

```bash
git switch main
dvc checkout
wc -l raw.csv
dvc status
```

![LAB 4 ขั้น 4ง กลับมารุ่นปัจจุบัน](images/lab4-04d.gif)

```text
$ git switch main
Previous HEAD position was b3b4595 Add remote storage
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
$ dvc checkout
M       raw.csv
$ wc -l raw.csv
1667 raw.csv
$ dvc status
Data and pipelines are up to date.
```

**ตรวจผล** กลับมา 1,667 บรรทัด และ `Data and pipelines are up to date.`

## โจทย์ฝึก

**ข้อ 1** DVC เก็บเฉพาะส่วนที่เปลี่ยน หรือเก็บทั้งไฟล์ทุกรุ่น ตรวจจากขนาดในห้องเก็บของ

<details><summary>ดูเฉลย</summary>

```bash
find .dvc/cache -type f -size +1k -exec ls -l {} +
```

```text
$ find .dvc/cache -type f -size +1k -exec ls -l {} +
-r--r--r-- 1 root root 262401 Jan  2 15:57 .dvc/cache/files/md5/53/e972e16b095c35e09b703f9ca58d41
-r--r--r-- 1 root root 135212 Jan  2 15:57 .dvc/cache/files/md5/f7/20b6420816a3e284e2e3bd48a71464
```

เก็บทั้งไฟล์ทุกรุ่น จึงเห็นสองไฟล์ขนาด 135,212 และ 262,401 bytes DVC ไม่ได้ทำให้ข้อมูลเล็กลง แต่ทำให้เลือกรับเฉพาะรุ่นที่ใช้ได้

</details>

## สรุป

- ออกรุ่นใหม่ `dvc add` → `git commit` → `git tag` → `dvc push` → `git push`
- ย้อนรุ่น `git switch --detach <tag>` → `dvc checkout` (ถ้าในเครื่องไม่มี ใช้ `dvc pull`)

จบสัปดาห์แรก ตอนนี้ทีมเก็บข้อมูลได้ทุกรุ่นแล้ว แต่ยังไม่มีโมเดล

[LAB 5 · ให้ DVC จำขั้นตอนแทนเรา →](../../week06/00_LAB5/README.md)
