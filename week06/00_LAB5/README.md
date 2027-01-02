# LAB 5 · ให้ DVC จำขั้นตอนแทนเรา

[← LAB 4](../../week05/03_LAB4/README.md) · [Week 06](../README.md) · [LAB 6 →](../01_LAB6/README.md)

## วัตถุประสงค์

มินมีข้อมูลพร้อมแล้ว จึงเริ่มสร้างโมเดล งานมีสองขั้น คือแยกข้อมูล แล้วฝึกโมเดล แล็บนี้เขียนขั้นตอนเป็น**สูตร** แล้วให้ DVC ตัดสินว่าต้องทำขั้นไหนใหม่

เมื่อจบแล็บ ผู้เรียนจะสามารถ

1. เขียนสูตรของแต่ละขั้นด้วย `dvc stage add` โดยบอกว่าขั้นนั้นอ่านอะไรและสร้างอะไร
2. สั่ง `dvc repro` แล้วอธิบายได้ว่าทำไมบางขั้นถูกข้าม

![สายพานสามเครื่อง prepare, train, evaluate มินกดปุ่ม dvc repro ปุ่มเดียว](../assets/pipeline.jpg)

ภาพนี้คือเป้าหมายของทั้งสัปดาห์ แล็บนี้สร้างสองเครื่องแรก ส่วน `evaluate` เพิ่มใน LAB 7

| ศัพท์ | ความหมาย | ตัวอย่างในขั้นฝึกโมเดล |
|---|---|---|
| stage | งานหนึ่งขั้น คือคำสั่งหนึ่งคำสั่ง | `python train.py` |
| deps | สิ่งที่ขั้นนั้นอ่าน รวมถึงโค้ดของตัวเอง | `train.py`, `train.csv` |
| outs | สิ่งที่ขั้นนั้นสร้าง DVC เก็บให้เอง | `model.joblib` |

สูตรอยู่ใน `dvc.yaml` ซึ่ง**คนเขียน** ส่วนบันทึกว่ารอบล่าสุดใช้อะไรและได้อะไรอยู่ใน `dvc.lock` ซึ่ง **DVC เขียน**

## เริ่มแล็บ · ล็อกอินเข้า devtools

ถ้าเพิ่งเปิดคอมพิวเตอร์ใหม่ ให้พิมพ์ `docker start devtools dev2` ใน PowerShell ก่อน

```powershell
ssh -p 2222 root@localhost
```

ใส่รหัสผ่าน `passwd` ในแล็บนี้**คุณคือมิน**

## 1. ลองทำด้วยมือก่อน

**ก. รันทีละขั้น**

```bash
cd /workspace/digit8-lab/min
cp ../files/lab5/* .
python prepare.py
python train.py
```

![LAB 5 ขั้น 1ก รันทีละขั้น](images/lab5-01a.gif)

```text
$ cp ../files/lab5/* .
$ python prepare.py
train.csv: 1306 images
test.csv: 360 images
$ python train.py
trained on 1306 images, k=3
```

`prepare.py` แยก `raw.csv` เป็น `train.csv` กับ `test.csv` ส่วน `train.py` ฝึกโมเดล KNN แล้วเก็บเป็น `model.joblib` KNN ตัดสินจากภาพที่คล้ายที่สุด `k` ภาพ ค่า `k` เก็บไว้ใน `params.yaml` (เรื่องนี้จะกลับมาใน LAB 6)

**ข. มีอะไรน่ากังวลบ้าง**

```bash
git status --short
```

![LAB 5 ขั้น 1ข มีอะไรน่ากังวลบ้าง](images/lab5-01b.gif)

```text
$ git status --short
?? model.joblib
?? params.yaml
?? prepare.py
?? test.csv
?? train.csv
?? train.py
```

เจอปัญหาสองอย่าง อย่างแรก Git เห็นไฟล์ข้อมูลกับโมเดล และพร้อมจะเก็บเข้าประวัติถ้าเผลอ `git add .` อย่างที่สอง พรุ่งนี้ถ้าข้อมูลเปลี่ยน **คุณต้องจำเองว่าต้องรันอะไรบ้างและเรียงอย่างไร** ถ้าข้ามไปหนึ่งขั้นก็ไม่มีใครเตือน **ตอนนี้ยังไม่ต้อง commit**

## 2. เขียนสูตรขั้นที่หนึ่ง

**ก. ประกาศขั้น prepare**

```bash
dvc stage add -n prepare -d prepare.py -d raw.csv -o train.csv -o test.csv python prepare.py
cat dvc.yaml
```

![LAB 5 ขั้น 2ก ประกาศขั้น prepare](images/lab5-02a.gif)

```text
$ dvc stage add -n prepare -d prepare.py -d raw.csv -o train.csv -o test.csv python prepare.py
Added stage 'prepare' in 'dvc.yaml'

To track the changes with git, run:

	git add .gitignore dvc.yaml

To enable auto staging, run:

	dvc config core.autostage true
$ cat dvc.yaml
stages:
  prepare:
    cmd: python prepare.py
    deps:
    - prepare.py
    - raw.csv
    outs:
    - test.csv
    - train.csv
```

| ตัวเลือก | ความหมาย |
|---|---|
| `-n` | ชื่อขั้น |
| `-d` | สิ่งที่อ่าน ใส่ `-d` หนึ่งครั้งต่อหนึ่งไฟล์ |
| `-o` | สิ่งที่สร้าง |
| ท้ายบรรทัด | คำสั่งที่ใช้ทำขั้นนี้ |

คำสั่งนี้แค่เขียนสูตร ยังไม่ได้รันอะไร

> ถ้าขึ้น `already tracked by SCM` แปลว่าเผลอ commit ไฟล์ข้อมูลไปแล้ว ให้พิมพ์ `git rm -r --cached train.csv test.csv model.joblib` แล้ว commit จากนั้นข้ามไปขั้น ข ได้เลย

**ข. ให้ DVC ทำตามสูตร**

```bash
dvc repro
```

![LAB 5 ขั้น 2ข ให้ DVC ทำตามสูตร](images/lab5-02b.gif)

```text
$ dvc repro
'raw.csv.dvc' didn't change, skipping
Running stage 'prepare':
> python prepare.py
train.csv: 1306 images
test.csv: 360 images
Generating lock file 'dvc.lock'
Updating lock file 'dvc.lock'

To track the changes with git, run:

	git add dvc.lock

To enable auto staging, run:

	dvc config core.autostage true
Use `dvc push` to send your updates to remote storage.
```

**ค. สั่งซ้ำอีกรอบ**

ลองทายก่อนว่า DVC จะทำอะไร

```bash
dvc repro
```

![LAB 5 ขั้น 2ค สั่งซ้ำอีกรอบ](images/lab5-02c.gif)

```text
$ dvc repro
'raw.csv.dvc' didn't change, skipping
Stage 'prepare' didn't change, skipping
Data and pipelines are up to date.
```

รอบแรก `Running stage 'prepare'` รอบที่สอง `didn't change, skipping` เพราะโค้ดและข้อมูลที่ขั้นนี้อ่านยังเหมือนเดิม

## 3. ต่อขั้นที่สอง

**ก. ประกาศขั้น train แล้วรัน**

```bash
dvc stage add -n train -d train.py -d train.csv -o model.joblib python train.py
dvc repro
```

![LAB 5 ขั้น 3ก ประกาศขั้น train แล้วรัน](images/lab5-03a.gif)

```text
$ dvc stage add -n train -d train.py -d train.csv -o model.joblib python train.py
Added stage 'train' in 'dvc.yaml'

To track the changes with git, run:

	git add .gitignore dvc.yaml

To enable auto staging, run:

	dvc config core.autostage true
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

DVC ข้าม `prepare` แล้วรัน `train` และรู้เองว่า `train` ต้องมาทีหลัง เพราะ `train.csv` เป็นสิ่งที่ `prepare` สร้าง และเป็นสิ่งที่ `train` อ่าน **เราไม่ต้องบอกลำดับ**

**ข. ดูว่า DVC บันทึกอะไรไว้**

```bash
tail -19 dvc.lock
```

![LAB 5 ขั้น 3ข ดูว่า DVC บันทึกอะไรไว้](images/lab5-03b.gif)

```text
$ tail -19 dvc.lock
      hash: md5
      md5: c41067983494a9a34eb7883beeb59840
      size: 198175
  train:
    cmd: python train.py
    deps:
    - path: train.csv
      hash: md5
      md5: c41067983494a9a34eb7883beeb59840
      size: 198175
    - path: train.py
      hash: md5
      md5: efc59723a05137fe91e1900f3e813f99
      size: 397
    outs:
    - path: model.joblib
      hash: md5
      md5: a2ff87d7070be6554e2fa7608cb6ae3b
      size: 679956
```

ทุกไฟล์ที่ขั้น `train` อ่านและสร้างมีรหัส `md5` กำกับ เป็นวิธีเดียวกับบัตรใน LAB 1 รอบหน้า DVC จะเทียบรหัสเหล่านี้เพื่อตัดสินว่าต้องรันใหม่ไหม

## 4. ให้ Git เก็บสูตร

```bash
git add .
git status --short
git commit -q -m "Add pipeline"
dvc status
```

![LAB 5 ขั้น 4 ให้ Git เก็บสูตร](images/lab5-04a.gif)

```text
$ git add .
$ git status --short
M  .gitignore
A  dvc.lock
A  dvc.yaml
A  params.yaml
A  prepare.py
A  train.py
$ git commit -q -m "Add pipeline"
$ dvc status
Data and pipelines are up to date.
```

**ตรวจผล** Git เก็บโค้ด `dvc.yaml` และ `dvc.lock` แต่ไม่มี `train.csv`, `test.csv` หรือ `model.joblib` แล้ว เพราะ DVC เพิ่มลง `.gitignore` ให้ ไฟล์ที่สร้างจากสูตรจึง**ไม่ต้อง** `dvc add`

## โจทย์ฝึก

**ข้อ 1** ลอง `dvc add model.joblib` จะเกิดอะไรขึ้น

<details><summary>ดูเฉลย</summary>

```bash
dvc add model.joblib
```

```text
$ dvc add model.joblib
ERROR: cannot update 'model.joblib': overlaps with an output of stage: 'train' in 'dvc.yaml'.
Run the pipeline or use 'dvc commit' to force update it.
```

DVC ไม่ยอม เพราะไฟล์นี้เป็น output ของขั้น `train` อยู่แล้ว หนึ่งไฟล์มีเจ้าของได้คนเดียว

</details>

**ข้อ 2** ลบ `model.joblib` แล้วจะเอากลับมาโดยไม่ฝึกใหม่ได้ไหม

<details><summary>ดูเฉลย</summary>

```bash
rm model.joblib
dvc checkout
```

```text
$ rm model.joblib
$ dvc checkout
A       model.joblib
```

ได้ เพราะ DVC เก็บ output ของทุกขั้นเข้าห้องเก็บของแล้ว และ `dvc.lock` ทำหน้าที่เป็นบัตรให้

</details>

## สรุป

- `dvc stage add` เขียนสูตร · `dvc repro` ทำเฉพาะขั้นที่จำเป็น
- ลำดับของงานมาจากไฟล์ที่ต่อกัน ไม่ใช่จากบรรทัดไหนเขียนก่อน

[LAB 6 · DVC รู้เท่าที่เราบอก →](../01_LAB6/README.md)
