# LAB 7 · วัดผลแล้วตัดสินใจ

[← LAB 6](../01_LAB6/README.md) · [Week 06](../README.md) · [LAB 8 →](../03_LAB8/README.md)

## วัตถุประสงค์

มินมีโมเดลแล้ว แต่ไปรษณีย์ร้องเรียนว่าจดหมายที่มี**เลข 8** ไปผิดที่บ่อย แล็บนี้เพิ่มขั้นวัดผลลงในสูตร แล้วใช้คะแนนตัดสินว่าโมเดลนี้ใช้ได้หรือยัง

เมื่อจบแล็บ ผู้เรียนจะสามารถ

1. เพิ่มขั้นวัดผลที่เก็บคะแนนไว้ใน Git ด้วย `-M`
2. อ่านภาพรวมของ pipeline ด้วย `dvc dag` และอ่านคะแนนด้วย `dvc metrics show`
3. แยกได้ว่า “pipeline รันผ่าน” กับ “โมเดลผ่านเกณฑ์” เป็นคนละเรื่อง

![กระดานคะแนนขึ้น 91.9% แต่ถังจดหมายที่ส่งผิดเต็มไปด้วยเลข 8](../assets/digit8.jpg)

**เกณฑ์ที่ทีมตกลงกันไว้ก่อนดูผล** ต้องผ่านทั้งสองข้อ

- accuracy อย่างน้อย 90% ของภาพทดสอบทั้งหมด 360 ภาพ
- recall ของเลข 8 อย่างน้อย 80% คือเลข 8 จริง 35 ภาพ ต้องอ่านถูกอย่างน้อย 28 ภาพ

## เริ่มแล็บ · ล็อกอินเข้า devtools

```powershell
ssh -p 2222 root@localhost
```

ใส่รหัสผ่าน `passwd` ในแล็บนี้**คุณคือมิน**

## 1. เพิ่มขั้นวัดผล

**ก. ประกาศขั้น evaluate**

```bash
cd /workspace/digit8-lab/min
cp ../files/lab7/evaluate.py .
dvc stage add -n evaluate -d evaluate.py -d test.csv -d model.joblib -M metrics.json python evaluate.py
dvc repro
```

![LAB 7 ขั้น 1ก ประกาศขั้น evaluate](images/lab7-01a.gif)

```text
$ cp ../files/lab7/evaluate.py .
$ dvc stage add -n evaluate -d evaluate.py -d test.csv -d model.joblib -M metrics.json python evaluate.py
Added stage 'evaluate' in 'dvc.yaml'

To track the changes with git, run:

	git add dvc.yaml

To enable auto staging, run:

	dvc config core.autostage true
$ dvc repro
'raw.csv.dvc' didn't change, skipping
Stage 'prepare' didn't change, skipping
Stage 'train' didn't change, skipping
Running stage 'evaluate':
> python evaluate.py
{'correct': 331, 'accuracy': 0.9194}
Updating lock file 'dvc.lock'

To track the changes with git, run:

	git add dvc.lock

To enable auto staging, run:

	dvc config core.autostage true
Use `dvc push` to send your updates to remote storage.
```

`-M` คือไฟล์คะแนน ต่างจาก `-o` ตรงที่ DVC ไม่เก็บเข้าห้องเก็บของ เพราะเป็นไฟล์ข้อความเล็ก ๆ ที่ให้ Git เก็บได้เลย

**ข. ดูภาพรวมของสูตร**

```bash
dvc dag
```

![LAB 7 ขั้น 1ข ดูภาพรวมของสูตร](images/lab7-01b.gif)

```text
$ dvc dag
       +-------------+
       | raw.csv.dvc |
       +-------------+
              *
              *
              *
         +---------+
         | prepare |
         +---------+
         **        **
       **            *
      *               **
+-------+               *
| train |             **
+-------+            *
         **        **
           **    **
             *  *
        +----------+
        | evaluate |
        +----------+
```

`prepare` แตกเป็นสองเส้น เส้นหนึ่งพา `train.csv` ไปฝึก อีกเส้นพา `test.csv` ไปวัดผล**โดยไม่ผ่านการฝึก** ภาพแบบนี้เรียกว่า DAG คือกราฟที่มีทิศทางและไม่วนกลับ

**ค. อ่านคะแนน**

```bash
dvc metrics show
```

![LAB 7 ขั้น 1ค อ่านคะแนน](images/lab7-01c.gif)

```text
$ dvc metrics show
Path          accuracy    correct
metrics.json  0.9194      331
```

ถูก 331 จาก 360 ภาพ คือ 91.9% เกินเกณฑ์ข้อแรกแล้ว **หลักฐานนี้พอตอบข้อร้องเรียนเรื่องเลข 8 หรือยัง**

## 2. วัดให้ตรงกับข้อร้องเรียน

**ก. เปลี่ยนวิธีวัด**

ไฟล์ใหม่นับเลข 8 แยกให้ด้วย ลองทายก่อนว่าขั้นไหนจะรันใหม่บ้าง

```bash
cp ../files/lab7/evaluate_digit8.py evaluate.py
dvc status
dvc repro
```

![LAB 7 ขั้น 2ก เปลี่ยนวิธีวัด](images/lab7-02a.gif)

```text
$ cp ../files/lab7/evaluate_digit8.py evaluate.py
$ dvc status
evaluate:
	changed deps:
		modified:           evaluate.py
$ dvc repro
'raw.csv.dvc' didn't change, skipping
Stage 'prepare' didn't change, skipping
Stage 'train' didn't change, skipping
Running stage 'evaluate':
> python evaluate.py
{'correct': 331, 'accuracy': 0.9194, 'correct8': 7, 'recall8': 0.2}
Updating lock file 'dvc.lock'

To track the changes with git, run:

	git add dvc.lock

To enable auto staging, run:

	dvc config core.autostage true
Use `dvc push` to send your updates to remote storage.
```

รันเฉพาะ `evaluate` โมเดลยังเป็นตัวเดิม เราเปลี่ยนแค่วิธีวัด

**ข. อ่านคะแนนอีกครั้ง**

```bash
dvc metrics show
```

![LAB 7 ขั้น 2ข อ่านคะแนนอีกครั้ง](images/lab7-02b.gif)

```text
$ dvc metrics show
Path          accuracy    correct    correct8    recall8
metrics.json  0.9194      331        7           0.2
```

เลข 8 อ่านถูกแค่ **7 จาก 35 ภาพ** หรือ 20% ค่าเฉลี่ยรวมซ่อนเรื่องนี้ไว้ เพราะเลข 8 มีไม่ถึงหนึ่งในสิบของทั้งหมด

![ภาพเลข 8 ทั้ง 35 ภาพในชุดทดสอบ โมเดล A อ่านถูก 7 ภาพ](../assets/eights-model-a.png)

**ค. ตรวจกับเกณฑ์**

`audit.py` เป็นสคริปต์ของวิชา ไม่ได้อยู่ในสูตร ใช้วัดโมเดลในโฟลเดอร์ซ้ำอีกครั้ง แล้วเทียบกับรายงานและเกณฑ์

```bash
cp ../files/lab7/audit.py .
python audit.py
```

![LAB 7 ขั้น 2ค ตรวจกับเกณฑ์](images/lab7-02c.gif)

```text
$ cp ../files/lab7/audit.py .
$ python audit.py
report says : 331/360 correct, digit 8: 7/35
this model  : 331/360 correct, digit 8: 7/35
same scores : YES
good enough : NO, digit 8 must reach 80%
```

สองบรรทัดล่างตอบคนละคำถาม `same scores` คะแนนตรงกับรายงานไหม และ `good enough` ผ่านเกณฑ์ไหม โมเดลนี้**ยังไม่ผ่านเกณฑ์** ทั้งที่ pipeline รันสำเร็จทุกขั้น

## 3. เก็บรุ่นนี้ไว้ตรวจสอบ

**ก. บันทึกและตั้งชื่อรุ่น**

โมเดลที่ไม่ผ่านก็ต้องเก็บ เพราะเป็นหลักฐานของข้อร้องเรียน

```bash
git add .
git commit -q -m "Model A"
git tag model-a
```

![LAB 7 ขั้น 3ก บันทึกและตั้งชื่อรุ่น](images/lab7-03a.gif)

**ข. ส่งให้ครบสองช่องทาง**

```bash
dvc push
dvc status -c
git push origin main --tags
```

![LAB 7 ขั้น 3ข ส่งให้ครบสองช่องทาง](images/lab7-03b.gif)

```text
$ dvc push
3 files pushed
$ dvc status -c
Cache and remote 'storage' are in sync.
$ git push origin main --tags
Enumerating objects: 21, done.
Counting objects: 100% (21/21), done.
Delta compression using up to 32 threads
Compressing objects: 100% (17/17), done.
Writing objects: 100% (19/19), 2.96 KiB | 2.96 MiB/s, done.
Total 19 (delta 6), reused 0 (delta 0), pack-reused 0 (from 0)
To dev2:/srv/git/digit8.git
   911c65c..5ef81f5  main -> main
 * [new tag]         model-a -> model-a
```

**ตรวจผล** `in sync` และมี `[new tag] model-a` ข้อมูลที่ส่งเพิ่มมีสามไฟล์ คือ `train.csv`, `test.csv` และ `model.joblib`

## โจทย์ฝึก

**ข้อ 1** ถ้าเปลี่ยนแต่ละอย่างต่อไปนี้ ขั้นไหนจะรันใหม่ เขียนคำตอบก่อนเปิดเฉลย (ก) `evaluate.py` (ข) `k` ใน `params.yaml` (ค) `raw.csv`

<details><summary>ดูเฉลย</summary>

| เปลี่ยนอะไร | prepare | train | evaluate | เพราะ |
|---|---|---|---|---|
| `evaluate.py` | ข้าม | ข้าม | **รัน** | มีแค่ `evaluate` ที่อ่านไฟล์นี้ |
| `k` | ข้าม | **รัน** | **รัน** | โมเดลเปลี่ยน ขั้นที่อ่านโมเดลจึงต้องรันตาม |
| `raw.csv` | **รัน** | **รัน** | **รัน** | เปลี่ยนที่ต้นทาง |

</details>

**ข้อ 2** ถ้าขั้นหนึ่งทำงานไม่สำเร็จ ขั้นที่รอผลจากมันจะทำต่อไหม ลองตั้ง `k` เป็น 0 ซึ่ง KNN ใช้ไม่ได้

<details><summary>ดูเฉลย</summary>

`2>&1 | tail -3` คือให้แสดงแค่สามบรรทัดสุดท้าย เพราะข้อความ error ของ Python ยาวมาก

```bash
sed -i 's/k: 3/k: 0/' params.yaml
dvc repro 2>&1 | tail -3
git restore params.yaml
dvc repro
git status --short
```

```text
$ sed -i 's/k: 3/k: 0/' params.yaml
$ dvc repro 2>&1 | tail -3
    raise InvalidParameterError(
sklearn.utils._param_validation.InvalidParameterError: The 'n_neighbors' parameter of KNeighborsClassifier must be an int in the range [1, inf) or None. Got 0 instead.
ERROR: failed to reproduce 'train': failed to run: python train.py, exited with 1
$ git restore params.yaml
$ dvc repro
'raw.csv.dvc' didn't change, skipping
Stage 'prepare' didn't change, skipping
Stage 'train' is cached - skipping run, checking out outputs

Stage 'evaluate' didn't change, skipping
Use `dvc push` to send your updates to remote storage.
$ git status --short
```

DVC หยุดที่ `train` ทันที และ**ไม่รัน** `evaluate` เพราะขั้นนี้ต้องรอโมเดลจาก `train` โปรแกรม Python บอก DVC ว่าไม่สำเร็จด้วยการจบแบบมี error (`exited with 1`) เมื่อคืนค่าเดิมแล้ว DVC หยิบผลที่เคยทำไว้กลับมา

</details>

## สรุป

- คะแนนเก็บใน Git ด้วย `-M` จึงดูย้อนหลังได้คู่กับโค้ด
- pipeline รันผ่านแปลว่า**วัดได้ครบ** ไม่ได้แปลว่า**โมเดลดีพอ**

ทีมข้อมูลตรวจสอบแล้วพบว่า ส่งภาพเลข 8 มาไม่ครบ

[LAB 8 · เลข 8 ที่ตกหล่นมาถึง →](../03_LAB8/README.md)
