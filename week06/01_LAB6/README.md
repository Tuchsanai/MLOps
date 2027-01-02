# LAB 6 · DVC รู้เท่าที่เราบอก

[← LAB 5](../00_LAB5/README.md) · [Week 06](../README.md) · [LAB 7 →](../02_LAB7/README.md)

## วัตถุประสงค์

`train.py` อ่านค่า `k` จาก `params.yaml` แต่สูตรที่เขียนใน LAB 5 ไม่ได้บอกเรื่องนี้ไว้ แล็บนี้จะดูว่าเกิดอะไรขึ้นเมื่อสูตรบอกไม่ครบ แล้วแก้ให้ถูก

เมื่อจบแล็บ ผู้เรียนจะสามารถ

1. บอกได้ว่าสูตรที่ประกาศไม่ครบทำให้เกิดอะไรขึ้น
2. แก้สูตรใน `dvc.yaml` ด้วยตัวเอง
3. ทายได้ว่าการเปลี่ยนแปลงแบบไหนทำให้ขั้นไหนรันใหม่

**กฎข้อเดียวของแล็บนี้** DVC ไม่ได้อ่านโค้ด จึงรู้แค่สิ่งที่ประกาศไว้ใน `dvc.yaml`

| ประกาศด้วย | ใช้กับ |
|---|---|
| `deps` (`-d`) | ไฟล์ที่ขั้นนั้นอ่าน |
| `params` (`-p`) | ค่าแต่ละค่าใน `params.yaml` |
| `outs` (`-o`) | ไฟล์ที่ขั้นนั้นสร้าง |

## เริ่มแล็บ · ล็อกอินเข้า devtools

```powershell
ssh -p 2222 root@localhost
```

ใส่รหัสผ่าน `passwd` ในแล็บนี้**คุณคือมิน**

## 1. เปลี่ยนค่าที่ไม่ได้ประกาศ

`k` คือจำนวนภาพที่คล้ายที่สุดที่ KNN ใช้ออกเสียง ลองเปลี่ยนจาก 3 เป็น 5 แล้วทายก่อนกด Enter ว่า DVC จะฝึกใหม่ไหม

```bash
cd /workspace/digit8-lab/min
sed -i 's/k: 3/k: 5/' params.yaml
cat params.yaml
dvc repro
```

![LAB 6 ขั้น 1 เปลี่ยนค่าที่ไม่ได้ประกาศ](images/lab6-01a.gif)

```text
$ sed -i 's/k: 3/k: 5/' params.yaml
$ cat params.yaml
k: 5
$ dvc repro
'raw.csv.dvc' didn't change, skipping
Stage 'prepare' didn't change, skipping
Stage 'train' didn't change, skipping
Data and pipelines are up to date.
```

DVC ตอบว่า `up to date` ทั้งที่ค่าเปลี่ยนไปแล้ว **โมเดลในโฟลเดอร์ยังเป็นของ k=3** นี่คือความผิดพลาดที่อันตรายที่สุดของ pipeline เพราะไม่มี error ให้เห็น

![หุ่นยนต์ DVC ตรวจตามรายการที่มีแค่ train.py กับ train.csv จึงไม่เห็นว่ามีคนหมุนปุ่ม k อยู่ข้างหลัง](../assets/hidden-k.jpg)

## 2. แก้สูตร

**ก. เพิ่ม params ลงใน dvc.yaml**

`dvc.yaml` เป็นไฟล์ข้อความธรรมดา เปิดแก้ด้วย `nano` หรือ VS Code ได้ ให้เพิ่มสองบรรทัดนี้ใต้ `- train.py` ของขั้น `train`

```yaml
    params:
    - k
```

หรือใช้คำสั่งนี้ซึ่งเติมให้เหมือนกัน แล้วดูว่าสูตรเปลี่ยนตรงไหน

```bash
sed -i '/- train.py/a\    params:\n    - k' dvc.yaml
git diff dvc.yaml
```

![LAB 6 ขั้น 2ก เพิ่ม params ลงใน dvc.yaml](images/lab6-02a.gif)

```text
$ sed -i '/- train.py/a\    params:\n    - k' dvc.yaml
$ git diff dvc.yaml
diff --git a/dvc.yaml b/dvc.yaml
index 6c50d2a..335a6ac 100644
--- a/dvc.yaml
+++ b/dvc.yaml
@@ -12,5 +12,7 @@ stages:
     deps:
     - train.csv
     - train.py
+    params:
+    - k
     outs:
     - model.joblib
```

**ข. รันอีกครั้ง**

```bash
dvc repro
```

![LAB 6 ขั้น 2ข รันอีกครั้ง](images/lab6-02b.gif)

```text
$ dvc repro
'raw.csv.dvc' didn't change, skipping
Stage 'prepare' didn't change, skipping
Running stage 'train':
> python train.py
trained on 1306 images, k=5
Updating lock file 'dvc.lock'

To track the changes with git, run:

	git add dvc.lock

To enable auto staging, run:

	dvc config core.autostage true
Use `dvc push` to send your updates to remote storage.
```

คราวนี้ฝึกใหม่ด้วย `k=5` แล้ว

## 3. พิสูจน์ว่า DVC เห็นค่า k

เปลี่ยนกลับเป็น 3 แล้วถาม `dvc status` **ก่อน** สั่ง `dvc repro` จะได้รู้ว่ากำลังจะเกิดอะไรขึ้นเพราะอะไร

```bash
sed -i 's/k: 5/k: 3/' params.yaml
dvc status
dvc repro
```

![LAB 6 ขั้น 3 พิสูจน์ว่า DVC เห็นค่า k](images/lab6-03a.gif)

```text
$ sed -i 's/k: 5/k: 3/' params.yaml
$ dvc status
train:
	changed deps:
		params.yaml:
			modified:           k
$ dvc repro
'raw.csv.dvc' didn't change, skipping
Stage 'prepare' didn't change, skipping
Running stage 'train':
> python train.py
trained on 1306 images, k=3
Updating lock file 'dvc.lock'

To track the changes with git, run:

	git add dvc.lock

To enable auto staging, run:

	dvc config core.autostage true
Use `dvc push` to send your updates to remote storage.
```

`modified: k` DVC เห็นค่านี้แล้ว และรันเฉพาะ `train` เพราะ `prepare` ไม่ได้ใช้ `k`

## 4. DVC ดูอะไรเวลาตัดสินว่าเปลี่ยน

**ก. เวลาแก้ไขของไฟล์**

`touch` ทำให้ไฟล์ดูเหมือนเพิ่งถูกแก้ แต่เนื้อหาเหมือนเดิม ลองทายก่อนกด Enter

```bash
touch train.py
dvc status
```

![LAB 6 ขั้น 4ก เวลาแก้ไขของไฟล์](images/lab6-04a.gif)

```text
$ touch train.py
$ dvc status
Data and pipelines are up to date.
```

**ข. เนื้อหาของไฟล์**

เติม comment หนึ่งบรรทัด ซึ่งไม่มีผลกับโมเดลเลย

```bash
echo '# note' >> train.py
dvc status
```

![LAB 6 ขั้น 4ข เนื้อหาของไฟล์](images/lab6-04b.gif)

```text
$ echo '# note' >> train.py
$ dvc status
train:
	changed deps:
		modified:           train.py
```

`touch` ไม่มีผล แต่ comment มีผล DVC เทียบ**เนื้อหา**ด้วยรหัส `md5` ไม่ได้ดูเวลา และไม่ได้เข้าใจว่าโค้ดทำอะไร

**ค. คืนไฟล์ แล้วบันทึกสูตรที่แก้แล้ว**

```bash
git restore train.py
git status --short
git commit -q -a -m "Declare k"
dvc status
```

![LAB 6 ขั้น 4ค คืนไฟล์ แล้วบันทึกสูตรที่แก้แล้ว](images/lab6-04c.gif)

```text
$ git restore train.py
$ git status --short
 M dvc.lock
 M dvc.yaml
$ git commit -q -a -m "Declare k"
$ dvc status
Data and pipelines are up to date.
```

**ตรวจผล** Git บันทึกแค่ `dvc.yaml` กับ `dvc.lock` และ DVC ตอบว่า `up to date` ซึ่งคราวนี้เชื่อได้

## โจทย์ฝึก

**ข้อ 1** เปลี่ยน `k` เป็น 5 แล้วรัน จากนั้นเปลี่ยนกลับเป็น 3 แล้วรันอีกครั้ง DVC ต้องฝึกใหม่ทั้งสองครั้งไหม

<details><summary>ดูเฉลย</summary>

```bash
sed -i 's/k: 3/k: 5/' params.yaml
dvc repro
sed -i 's/k: 5/k: 3/' params.yaml
dvc repro
git status --short
```

```text
$ sed -i 's/k: 3/k: 5/' params.yaml
$ dvc repro
'raw.csv.dvc' didn't change, skipping
Stage 'prepare' didn't change, skipping
Stage 'train' is cached - skipping run, checking out outputs
Updating lock file 'dvc.lock'

To track the changes with git, run:

	git add dvc.lock

To enable auto staging, run:

	dvc config core.autostage true
Use `dvc push` to send your updates to remote storage.
$ sed -i 's/k: 5/k: 3/' params.yaml
$ dvc repro
'raw.csv.dvc' didn't change, skipping
Stage 'prepare' didn't change, skipping
Stage 'train' is cached - skipping run, checking out outputs
Updating lock file 'dvc.lock'

To track the changes with git, run:

	git add dvc.lock

To enable auto staging, run:

	dvc config core.autostage true
Use `dvc push` to send your updates to remote storage.
$ git status --short
```

ไม่ต้องฝึกเลยสักครั้ง ขึ้น `is cached - skipping run` เพราะ DVC เคยทำทั้งสองค่านี้แล้วและเก็บผลไว้ จึงหยิบของเดิมมาให้

</details>

## สรุป

- ถ้าลืมประกาศ DVC จะบอกว่า `up to date` ทั้งที่ผลเก่าแล้ว
- ดู `dvc status` ก่อน `dvc repro` ทุกครั้ง
- DVC ตัดสินจากเนื้อหาของสิ่งที่ประกาศไว้ ไม่ใช่เวลา และไม่ใช่ความหมายของโค้ด

ตอนนี้มีโมเดลแล้ว แต่ยังไม่รู้ว่าเก่งแค่ไหน

[LAB 7 · วัดผลแล้วตัดสินใจ →](../02_LAB7/README.md)
