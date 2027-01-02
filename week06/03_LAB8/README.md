# LAB 8 · เลข 8 ที่ตกหล่นมาถึง

[← LAB 7](../02_LAB7/README.md) · [Week 06](../README.md) · [LAB 9 →](../04_LAB9/README.md)

## วัตถุประสงค์

ไปรษณีย์ส่งภาพเลข 8 ที่ตกหล่น 131 ภาพมาให้ มินจะออกโมเดลรุ่นใหม่โดย**ไม่แก้โค้ดเลย** แล้วตอบให้ได้ว่าดีขึ้นเท่าไรและเพราะอะไร

เมื่อจบแล็บ ผู้เรียนจะสามารถ

1. ออกโมเดลรุ่นใหม่จากข้อมูลรุ่นใหม่ด้วย `dvc repro` คำสั่งเดียว
2. เทียบคะแนนสองรุ่นด้วย `dvc metrics diff` และเทียบไฟล์ด้วย `dvc diff`
3. บอกได้ว่า tag หนึ่งชื่อผูกอะไรไว้ด้วยกันบ้าง

![บุรุษไปรษณีย์ส่งกล่องที่เต็มไปด้วยภาพเลข 8 ให้มินกับก้อง](../assets/eights-arrive.jpg)

## เริ่มแล็บ · ล็อกอินเข้า devtools

```powershell
ssh -p 2222 root@localhost
```

ใส่รหัสผ่าน `passwd` ในแล็บนี้**คุณคือมิน**

## 1. รับข้อมูลรอบที่ 3

```bash
cd /workspace/digit8-lab/min
python ../inbox.py 3
dvc add raw.csv
dvc status
```

![LAB 8 ขั้น 1 รับข้อมูลรอบที่ 3](images/lab8-01a.gif)

```text
$ python ../inbox.py 3
round 3: 1437 train images (139 of digit 8), 360 test images
$ dvc add raw.csv

To track the changes with git, run:

        git add raw.csv.dvc

To enable auto staging, run:

        dvc config core.autostage true
$ dvc status
prepare:
	changed deps:
		modified:           raw.csv
```

ภาพฝึกเลข 8 เพิ่มจาก 8 เป็น 139 ภาพ และ `dvc status` บอกว่า `prepare` ต้องทำใหม่เพราะ `raw.csv` เปลี่ยน

> ถ้าลืม `dvc add` แล้วสั่ง `dvc repro` เลย DVC จะออกบัตรใบใหม่ให้เอง สะดวกแต่ต้องระวัง เพราะไฟล์ที่เสียแบบใน LAB 1 ก็จะถูกรับเป็นรุ่นใหม่โดยไม่มีคำเตือน จึงควรดู `dvc status` ก่อนเสมอ

## 2. สร้างโมเดลรุ่นใหม่

**ก. คำสั่งเดียว**

```bash
dvc repro
```

![LAB 8 ขั้น 2ก คำสั่งเดียว](images/lab8-02a.gif)

```text
$ dvc repro
'raw.csv.dvc' didn't change, skipping
Running stage 'prepare':
> python prepare.py
train.csv: 1437 images
test.csv: 360 images
Updating lock file 'dvc.lock'

Running stage 'train':
> python train.py
trained on 1437 images, k=3
Updating lock file 'dvc.lock'

Running stage 'evaluate':
> python evaluate.py
{'correct': 355, 'accuracy': 0.9861, 'correct8': 32, 'recall8': 0.9143}
Updating lock file 'dvc.lock'

To track the changes with git, run:

	git add dvc.lock

To enable auto staging, run:

	dvc config core.autostage true
Use `dvc push` to send your updates to remote storage.
```

รันครบทั้งสามขั้นตามลำดับ โดยคุณไม่ต้องจำเอง

**ข. ดีขึ้นเท่าไร**

`dvc metrics diff` เทียบไฟล์คะแนนสองรุ่น ถ้าไม่ระบุชื่อรุ่นจะเทียบ commit ล่าสุด (`HEAD`) กับคะแนนในโฟลเดอร์ตอนนี้ (`workspace`)

```bash
dvc metrics diff
python audit.py
```

![LAB 8 ขั้น 2ข ดีขึ้นเท่าไร](images/lab8-02b.gif)

```text
$ dvc metrics diff
Path          Metric    HEAD    workspace    Change
metrics.json  accuracy  0.9194  0.9861       0.0667
metrics.json  correct   331     355          24
metrics.json  correct8  7       32           25
metrics.json  recall8   0.2     0.9143       0.7143
$ python audit.py
report says : 355/360 correct, digit 8: 32/35
this model  : 355/360 correct, digit 8: 32/35
same scores : YES
good enough : YES
```

เลข 8 อ่านถูกเพิ่มจาก 7 เป็น **32 จาก 35 ภาพ** และผ่านเกณฑ์ทั้งสองข้อ

![ภาพเลข 8 ชุดเดียวกัน โมเดล B อ่านถูก 32 ภาพ](../assets/eights-model-b.png)

> เลข 8 ถูกเพิ่ม 25 ภาพ แต่ยอดรวมเพิ่มแค่ 24 ภาพ แปลว่าเลขอื่นอ่านผิดเพิ่มหนึ่งภาพ คะแนนชุดนี้มาจากภาพทดสอบ 360 ภาพ จึงบอกได้แค่ว่าดีขึ้น**ในชุดทดสอบนี้**

## 3. เก็บเป็น model-b แล้วส่ง

```bash
git status --short
git commit -q -a -m "Model B"
git tag model-b
dvc push
dvc status -c
git push origin main --tags
```

![LAB 8 ขั้น 3 เก็บเป็น model-b แล้วส่ง](images/lab8-03a.gif)

```text
$ git status --short
 M dvc.lock
 M metrics.json
 M raw.csv.dvc
$ git commit -q -a -m "Model B"
$ git tag model-b
$ dvc push
3 files pushed
$ dvc status -c
Cache and remote 'storage' are in sync.
$ git push origin main --tags
Enumerating objects: 9, done.
Counting objects: 100% (9/9), done.
Delta compression using up to 32 threads
Compressing objects: 100% (5/5), done.
Writing objects: 100% (5/5), 671 bytes | 671.00 KiB/s, done.
Total 5 (delta 2), reused 0 (delta 0), pack-reused 0 (from 0)
To dev2:/srv/git/digit8.git
   5ef81f5..1522049  main -> main
 * [new tag]         model-b -> model-b
```

Git เห็นว่าเปลี่ยนแค่สามไฟล์ คือบัตรของข้อมูล บันทึกของ DVC และคะแนน **ไม่มีไฟล์โค้ดเปลี่ยนเลย**

## 4. อธิบายว่าอะไรทำให้ดีขึ้น

**ก. เทียบสองรุ่น**

ใส่ชื่อ tag สองชื่อเพื่อเทียบรุ่นที่บันทึกไว้ `dvc metrics diff` เทียบคะแนน ส่วน `dvc diff` บอกว่าไฟล์ไหนที่ DVC ดูแลเปลี่ยนไปบ้าง

```bash
dvc metrics diff model-a model-b
dvc diff model-a model-b
```

![LAB 8 ขั้น 4ก เทียบสองรุ่น](images/lab8-04a.gif)

```text
$ dvc metrics diff model-a model-b
Path          Metric    model-a    model-b    Change
metrics.json  accuracy  0.9194     0.9861     0.0667
metrics.json  correct   331        355        24
metrics.json  correct8  7          32         25
metrics.json  recall8   0.2        0.9143     0.7143
$ dvc diff model-a model-b
Modified:
    model.joblib
    raw.csv
    train.csv

files summary: 3 modified
```

**ข. ชุดทดสอบยังเป็นชุดเดิมไหม**

```bash
git diff model-a model-b --stat
```

![LAB 8 ขั้น 4ข ชุดทดสอบยังเป็นชุดเดิมไหม](images/lab8-04b.gif)

```text
$ git diff model-a model-b --stat
 dvc.lock     | 24 ++++++++++++------------
 metrics.json |  8 ++++----
 raw.csv.dvc  |  4 ++--
 3 files changed, 18 insertions(+), 18 deletions(-)
```

**ตรวจผล** ใน `dvc diff` มี `raw.csv`, `train.csv` และ `model.joblib` แต่**ไม่มี `test.csv`** แปลว่าใช้ข้อสอบชุดเดิม โค้ดกับ `params.yaml` ก็ไม่อยู่ในรายการของ Git คะแนนที่ต่างกันจึงมาจากข้อมูลฝึกอย่างเดียว

![กล่องที่มีป้าย model-b ผูกโค้ด ข้อมูล โมเดล และคะแนนไว้ด้วยกัน](../assets/one-tag.jpg)

## สรุป

- ข้อมูลเปลี่ยน → `dvc add` → `dvc repro` → เทียบ → commit → tag → ส่งสองช่องทาง
- หนึ่ง tag ผูกโค้ด ข้อมูล โมเดล และคะแนนที่เข้าคู่กันไว้ด้วยกัน

มินบอกว่ามีโมเดลสองรุ่นที่ตรวจสอบได้ คนที่ไม่เคยเห็นโปรเจกต์นี้จะเชื่อได้อย่างไร

[LAB 9 · ผู้ตรวจสอบคนใหม่ →](../04_LAB9/README.md)
