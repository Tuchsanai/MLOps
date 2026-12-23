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

## ภาพรวมของแล็บ

![ภาพรวม LAB 4 ทั้ง 7 ขั้น](images/lab4-00-overview.png)

## 1. มินลอง k=15 บน branch

```bash
cd /workspace/wine-lab
git status
git switch -c min-k15
echo '{"k": 15}' > params.json
python train.py
git add params.json
git commit -m "Set k to 15"
```

**ผลรันจริง**

![LAB 4 ขั้นที่ 1 พิมพ์ทีละคำสั่งพร้อมผลลัพธ์](images/lab4-01.gif)

```text
$ git status
On branch main
nothing to commit, working tree clean
$ git switch -c min-k15
Switched to a new branch 'min-k15'
$ echo '{"k": 15}' > params.json
$ python train.py
k=15 Accuracy: 0.981
$ git add params.json
$ git commit -m "Set k to 15"
[min-k15 c481b45] Set k to 15
 1 file changed, 1 insertion(+), 1 deletion(-)
```

จดไว้: **มิน k=15 ได้ 0.981**

## 2. ก้องตั้ง k=75 บน main

ก้องรีบแก้บน `main` ตรง ๆ

```bash
git switch main
echo '{"k": 75}' > params.json
python train.py
git add params.json
git commit -m "Set k to 75"
git log --oneline --graph --all
```

**ผลรันจริง**

![LAB 4 ขั้นที่ 2 พิมพ์ทีละคำสั่งพร้อมผลลัพธ์](images/lab4-02.gif)

```text
$ git switch main
Switched to branch 'main'
$ echo '{"k": 75}' > params.json
$ python train.py
k=75 Accuracy: 0.870
$ git add params.json
$ git commit -m "Set k to 75"
[main 8f9bae2] Set k to 75
 1 file changed, 1 insertion(+), 1 deletion(-)
$ git log --oneline --graph --all
* 8f9bae2 (HEAD -> main) Set k to 75
| * c481b45 (min-k15) Set k to 15
|/
*   64bef71 Merge branch 'check-data'
|\
| * 39ecf67 Add data check
* | 4faba0c Record result in README
|/
* 58994a7 Scale features before KNN
* 4d1ec7f Add KNN baseline
```

![main มี commit k=75 ส่วน min-k15 มี commit k=15 แก้บรรทัดเดียวกัน](images/lab4-02-graph.png)

จดไว้: **ก้อง k=75 ได้ 0.870** ต่ำกว่าเดิมที่ได้ 0.944 คะแนนบน `main` จึงตกทันที นี่คือเหตุผลที่ควรทดลองบน branch ก่อนเสมอ

## 3. Merge แล้วเกิด conflict

```bash
git merge min-k15
git status
```

**ผลรันจริง**

![LAB 4 ขั้นที่ 3 พิมพ์ทีละคำสั่งพร้อมผลลัพธ์](images/lab4-03.gif)

```text
$ git merge min-k15
Auto-merging params.json
CONFLICT (content): Merge conflict in params.json
Automatic merge failed; fix conflicts and then commit the result.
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

```bash
cat params.json
python train.py
```

**ผลรันจริง**

![LAB 4 ขั้นที่ 4 พิมพ์ทีละคำสั่งพร้อมผลลัพธ์](images/lab4-04.gif)

```text
$ cat params.json
<<<<<<< HEAD
{"k": 75}
=======
{"k": 15}
>>>>>>> min-k15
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

| บรรทัด | ความหมาย |
|---|---|
| `<<<<<<< HEAD` | เริ่มส่วนของ branch ที่เรายืนอยู่ (`main` ของก้อง) |
| `{"k": 75}` | ค่าบน `main` |
| `=======` | เส้นแบ่งสองฝั่ง |
| `{"k": 15}` | ค่าจาก branch ที่กำลังรวมเข้ามา |
| `>>>>>>> min-k15` | จบส่วนของ `min-k15` |

ตอนนี้ `train.py` รันไม่ได้ เพราะเครื่องหมายเหล่านี้อยู่ในไฟล์จริง ไฟล์จึงไม่ใช่ JSON ที่ถูกต้อง เวลา Python ขึ้น error ยาว ๆ ให้อ่าน**บรรทัดสุดท้าย**ก่อน

## 5. ยังไม่พร้อมแก้ ให้ถอยกลับก่อน

```bash
git merge --abort
git status
cat params.json
```

**ผลรันจริง**

![LAB 4 ขั้นที่ 5 พิมพ์ทีละคำสั่งพร้อมผลลัพธ์](images/lab4-05.gif)

```text
$ git merge --abort
$ git status
On branch main
nothing to commit, working tree clean
$ cat params.json
{"k": 75}
```

`git merge --abort` ยกเลิก merge ที่ค้างอยู่ แล้วพาไฟล์กลับไปเป็นแบบก่อนสั่ง merge ใช้ได้จนกว่าจะ commit แต่สิ่งที่แก้ค้างไว้จะหายไป

## 6. Merge อีกครั้ง แล้วเลือก k=15

สองคนดูคะแนนที่จดไว้ `k=15` ได้ 0.981 ส่วน `k=75` ได้ 0.870 จึงตกลงใช้ `k=15` วิธีแก้คือทำให้ไฟล์เหลือเฉพาะเนื้อหาที่ต้องการ และ**ไม่เหลือเครื่องหมาย conflict**

```bash
git merge min-k15
echo '{"k": 15}' > params.json
python train.py
git add params.json
git status
git commit -m "Merge min-k15, keep k=15"
```

**ผลรันจริง**

![LAB 4 ขั้นที่ 6 พิมพ์ทีละคำสั่งพร้อมผลลัพธ์](images/lab4-06.gif)

```text
$ git merge min-k15
Auto-merging params.json
CONFLICT (content): Merge conflict in params.json
Automatic merge failed; fix conflicts and then commit the result.
$ echo '{"k": 15}' > params.json
$ python train.py
k=15 Accuracy: 0.981
$ git add params.json
$ git status
On branch main
All conflicts fixed but you are still merging.
  (use "git commit" to conclude merge)

Changes to be committed:
	modified:   params.json

$ git commit -m "Merge min-k15, keep k=15"
[main 4728099] Merge min-k15, keep k=15
```

![merge commit M2 รวมสองเส้น main ได้ 0.981](images/lab4-06-graph.png)

ลำดับคือ **แก้ไฟล์ → รันตรวจ → `git add` → `git commit`** ในไฟล์นี้มีบรรทัดเดียวจึงใช้ `echo` เขียนทับได้ ถ้าไฟล์ยาวให้เปิดด้วย `nano params.json` หรือ VS Code แล้วลบเฉพาะบรรทัดเครื่องหมายกับค่าที่ไม่ใช้

> คำตอบของ conflict ไม่จำเป็นต้องเป็นของฝั่งใดฝั่งหนึ่ง จะเอาทั้งสองฝั่งหรือเขียนใหม่ก็ได้ ขอให้ทีมตกลงกันและรันผ่าน

## 7. ตรวจประวัติแล้วลบ branch

![มินกับก้องเห็นผล k = 15 ได้ 0.981 ตรงกัน](images/lab4-fixed.png)

```bash
cat params.json
python train.py
git log --oneline --graph
git branch -d min-k15
git branch
```

**ผลรันจริง**

![LAB 4 ขั้นที่ 7 พิมพ์ทีละคำสั่งพร้อมผลลัพธ์](images/lab4-07.gif)

```text
$ cat params.json
{"k": 15}
$ python train.py
k=15 Accuracy: 0.981
$ git log --oneline --graph
*   4728099 (HEAD -> main) Merge min-k15, keep k=15
|\
| * c481b45 (min-k15) Set k to 15
* | 8f9bae2 Set k to 75
|/
*   64bef71 Merge branch 'check-data'
|\
| * 39ecf67 Add data check
* | 4faba0c Record result in README
|/
* 58994a7 Scale features before KNN
* 4d1ec7f Add KNN baseline
$ git branch -d min-k15
Deleted branch min-k15 (was c481b45).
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
