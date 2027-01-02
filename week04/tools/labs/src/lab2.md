# LAB 2 · จัดระเบียบ commit ด้วย git reset

[← LAB 1](../00_LAB1/README.md) · [Week 04](../README.md) · [LAB 3 →](../02_LAB3/README.md)

## วัตถุประสงค์

คราวนี้งานที่พลาด**อยู่ใน commit แล้ว** มินสะกดข้อความผิด ลืมไฟล์ แบ่ง commit ย่อยเกินไป รวมสองเรื่องไว้ด้วยกัน และ commit ผิด branch ทุกอย่างยังอยู่ในเครื่อง ยังไม่ได้ push จึงถอยกลับมาจัดใหม่ได้ด้วย `git reset`

![มินรวมการ์ด wip สามใบลงในกล่องเดียว ก้องยกนิ้วให้](images/lab2-scene.png)

เมื่อจบแล็บ ผู้เรียนจะสามารถ

1. แก้ข้อความ เพิ่มไฟล์ที่ลืม และรวม commit ด้วย `--soft`
2. แยก commit ที่มีหลายเรื่องออกจากกัน
3. ย้าย commit ที่อยู่ผิด branch
4. ทิ้ง commit ด้วย `--hard` กู้คืนด้วย `git reflog` และบอกได้ว่างานใดกู้คืนไม่ได้

## ทฤษฎีที่ใช้ในแล็บนี้

`git reset` ย้าย **branch** ที่ `HEAD` ชี้อยู่ กลับไปยัง commit ที่ระบุ ทำให้ commit ที่อยู่หลังจากนั้นไม่อยู่ใน history ของ branch นี้แล้ว ส่วนการแก้ไขใน commit เหล่านั้นจะยังอยู่หรือถูกทิ้ง ขึ้นกับตัวเลือกที่ใช้

ทุกรูปแบบในตารางนี้มีขั้นให้ฝึกครบ

| รูปแบบคำสั่ง | Staging Area | Working Directory | ใช้เมื่อ | สไลด์ | ฝึกในขั้น |
|---|---|---|---|---|---|
| `git reset --soft <commit>` | งานยังรอ commit | ไม่เปลี่ยน | แก้ข้อความ เพิ่มไฟล์ หรือรวม commit | [11](../Week04_Git_Slides.html#11) | 1–2 |
| `git reset <commit>` | ตรงกับ `HEAD` ใหม่ | ไม่เปลี่ยน | แยก commit | [12](../Week04_Git_Slides.html#12) | 3 |
| `git reset --hard <commit>` | ตรงกับ `HEAD` ใหม่ | ตรงกับ `HEAD` ใหม่ | ทิ้งหรือย้าย commit | [13](../Week04_Git_Slides.html#13) | 4–5 |
| `git reset --hard origin/main` | ตรงกับ `origin/main` | ตรงกับ `origin/main` | กลับไปให้ตรงกับ GitHub | [14](../Week04_Git_Slides.html#14) | [LAB 3](../02_LAB3/README.md) ขั้น 5 |
| `git reflog` | ไม่เปลี่ยน | ไม่เปลี่ยน | ค้นหารหัส commit เพื่อกู้คืน | [14](../Week04_Git_Slides.html#14) | 5 |

`HEAD~1` คือถอยหนึ่ง commit ส่วน `HEAD~3` คือถอยสาม commit

> ⚠️ ใช้ `git reset` กับ commit ที่**ยังไม่ได้ push** เท่านั้น ถ้า push แล้วให้ใช้ `git revert` ใน LAB 3 และก่อนใช้ `--hard` ให้ตรวจด้วย `git status` ทุกครั้ง

## ภาพรวมของแล็บ

![ภาพรวม LAB 2 แบ่งเป็น 5 ส่วน: 1 เริ่มแล็บ · 2 --soft เก็บงานไว้ · 3 แยก commit · 4 อยู่ผิด branch · 5 กู้คืน commit](images/lab2-overview.png)

ภาพแบ่งงานเป็น 5 ส่วน ให้เดินตามถนนตามเลข 1–5 คู่มือนี้แบ่งงานในภาพเป็น 5 ขั้น ทำต่อในโฟลเดอร์ `/workspace/digit-lab` จาก LAB 1

| ส่วนในภาพ | ทำอะไร | ทำในขั้น |
|---|---|---|
| 1 · เริ่มแล็บ | ล็อกอินผ่าน SSH แล้วเข้าโฟลเดอร์ `digit-lab` | เริ่มแล็บ, 1ก |
| 2 · --soft เก็บงานไว้ | แก้ข้อความ เพิ่มไฟล์ที่ลืม และรวม 3 commit | 1–2 |
| 3 · แยก commit | แยก commit ที่มีสองเรื่อง | 3 |
| 4 · อยู่ผิด branch | ย้าย commit จาก `main` ไป branch ใหม่ | 4 |
| 5 · กู้คืน commit | ถอยเกินไปหนึ่ง commit แล้วกู้คืนด้วย `git reflog` | 5 |

## เริ่มแล็บ · ล็อกอินเข้า devtools

เปิด **Windows PowerShell** แล้วพิมพ์คำสั่งนี้ (ถ้าหน้าต่าง SSH จาก LAB 1 ยังเปิดอยู่ ใช้ต่อได้เลย)

```powershell
ssh -p 2222 root@localhost
```

ใส่รหัสผ่าน `passwd` เมื่อเห็น `root@devtools` แปลว่าเข้ามาแล้ว คำสั่งต่อจากนี้พิมพ์ใน devtools ทั้งหมด

## 1. แก้ไข commit ล่าสุดด้วย --soft

**สถานการณ์:** มินเขียน `check.py` ให้ตรวจว่ารหัสไปรษณีย์ทุกตัวมี 5 หลัก แล้วรีบ commit จึงพลาดสองเรื่อง คือสะกดข้อความผิด และลืมเพิ่มไฟล์

**ก. สร้างไฟล์ตรวจรหัส**

```bash
cd /workspace/digit-lab
git status
cat > check.py <<'EOF'
for line in open("postcodes.txt"):
    code = line.split()[0]
    assert len(code) == 5, line
print("Postcodes OK")
EOF
python check.py
echo 'Check codes: python check.py' >> README.md
```

**ข. commit โดยสะกดข้อความผิด**

`chek` ที่ถูกต้องคือ `check`

```bash
git add README.md
git commit -m "Add postcode chek"
git log --oneline -2
```

**ค. ถอย commit โดยเก็บงานไว้**

```bash
git reset --soft HEAD~1
git status
```

commit ที่สะกดผิดไม่อยู่ใน history แล้ว แต่งานของ commit นั้นยังรออยู่ใต้ `Changes to be committed`

**ง. commit อีกครั้งด้วยข้อความที่ถูกต้อง**

งานยังอยู่ใน Staging Area จึง**ไม่ต้อง `git add` ใหม่**

```bash
git commit -m "Add postcode check"
git status
```

ข้อความถูกต้องแล้ว แต่ `check.py` ยังอยู่ใต้ `Untracked files` แปลว่า commit นี้ยังไม่มี `check.py` ผู้อื่นจึงรัน `python check.py` ตามที่เขียนใน `README.md` ไม่ได้

**จ. ถอยอีกครั้ง เพื่อเพิ่มไฟล์ที่ลืม**

```bash
git reset --soft HEAD~1
git status
git log --oneline -2
```

| ไฟล์ | Working Directory | Staging Area | history |
|---|---|---|---|
| `README.md` | ไม่เปลี่ยน | ยังรอ commit | ไม่มี commit นี้แล้ว |
| `check.py` | ไม่เปลี่ยน | ยังไม่ได้เพิ่ม | ยังไม่เคยอยู่ |

**ฉ. เพิ่มไฟล์ แล้ว commit ใหม่**

```bash
git add check.py
git commit -m "Add postcode check"
git show --stat --oneline HEAD
```

**ตรวจผล** commit 10 มีครบสองไฟล์ `git show --stat` แสดงว่า commit นั้นเปลี่ยนไฟล์ใดบ้าง

**ทบทวนทฤษฎี** [สไลด์หน้า 11 ขั้น 1–6](../Week04_Git_Slides.html#11)

## 2. รวม 3 commit ย่อยเป็น commit เดียว

**สถานการณ์:** มินเพิ่มเขตทีละหนึ่ง แล้ว commit ทุกครั้งด้วยข้อความที่ไม่บอกว่าทำอะไร

![ก่อน: main ชี้ W3 ซึ่งต่อจาก W2, W1 และ commit 10 · หลัง: main ชี้ commit 11 ซึ่งต่อจาก commit 10 โดยตรง](images/lab2-graph2.png)

**ก. บันทึกย่อยระหว่างทำงาน**

```bash
echo '10510 Min Buri' >> postcodes.txt
git add postcodes.txt
git commit -m "wip"
echo '10900 Chatuchak' >> postcodes.txt
git add postcodes.txt
git commit -m "wip 2"
echo '10300 Dusit' >> postcodes.txt
git add postcodes.txt
git commit -m "wip 3"
git log --oneline -4
```

**ข. ถอย 3 commit โดยเก็บงานทั้งหมด**

```bash
git reset --soft HEAD~3
git status
git log --oneline -1
```

`wip` ทั้งสามไม่อยู่ใน history แล้ว แต่เขตทั้งสามยังรออยู่ใน Staging Area

**ค. commit ครั้งเดียวด้วยข้อความที่ชัดเจน**

```bash
git commit -m "Add three more areas"
git log --oneline -2
```

**ตรวจผล** `3 insertions(+)` แปลว่างานของทั้งสาม commit มารวมอยู่ใน commit 11

**ทบทวนทฤษฎี** [สไลด์หน้า 11 ขั้น 7–10](../Week04_Git_Slides.html#11.7)

## 3. แยก commit ที่มีสองเรื่อง

**สถานการณ์:** commit เดียวมีทั้งการเพิ่มเขต และการแก้โปรแกรมตรวจ หากวันหลังต้องการยกเลิกเรื่องเดียวจะทำไม่ได้

![ก่อน: main ชี้ U ซึ่งต่อจาก commit 11 · หลัง: main ชี้ commit 13 ซึ่งต่อจาก commit 12 และ 11](images/lab2-graph3.png)

**ก. commit สองเรื่องพร้อมกัน**

```bash
echo '10260 Bang Na' >> postcodes.txt
echo 'print(len(open("postcodes.txt").readlines()), "areas")' >> check.py
python check.py
git add .
git commit -m "Update"
git show --stat --oneline HEAD
```

**ข. ถอยโดยไม่ระบุตัวเลือก**

```bash
git reset HEAD~1
git status
```

| พื้นที่ | หลัง `--soft` (ขั้น 2) | หลัง `git reset` ไม่ระบุตัวเลือก (ขั้นนี้) |
|---|---|---|
| Staging Area | งานยังรอ commit | ตรงกับ `HEAD` จึงไม่มีงานรอ |
| Working Directory | ไม่เปลี่ยน | ไม่เปลี่ยน ทั้งสองไฟล์จึงขึ้น `modified` |

จึงเลือกใหม่ทีละไฟล์ได้

**ค. commit ทีละเรื่อง**

```bash
git add postcodes.txt
git commit -m "Add Bang Na"
git add check.py
git commit -m "Count areas in check"
git log --oneline -3
```

**ตรวจผล** จาก `Update` commit เดียว กลายเป็นสอง commit ที่อ่านข้อความแล้วรู้ว่าทำอะไร

**ทบทวนทฤษฎี** [สไลด์หน้า 12](../Week04_Git_Slides.html#12)

## 4. ย้าย commit ที่อยู่ผิด branch

**สถานการณ์:** มินเริ่มงานใหม่ที่ยังไม่เสร็จ แต่ลืมสร้าง branch จึง commit ลงบน `main`

![1 หลังสร้าง branch: main และ many-letters ชี้ commit D ตัวเดียวกัน · 2 หลัง git reset --hard HEAD~1: main ถอยไป commit 13 ส่วน many-letters ยังชี้ D](images/lab2-graph4.png)

**ก. commit งานทดลองบน main**

```bash
echo '# read many letters at once' > many.py
git add many.py
git commit -m "Start reading many letters"
git log --oneline -2
```

**ข. สร้าง branch ไว้ที่ commit นี้ก่อน**

`git branch <name>` สร้าง branch ใหม่ที่ commit ปัจจุบัน โดย `HEAD` ยังอยู่บน `main`

```bash
git branch many-letters
git log --oneline -2
```

ตอนนี้ `main` กับ `many-letters` ชี้ commit เดียวกัน

**ค. ถอย main กลับหนึ่ง commit**

ตรวจก่อนว่าไม่มีงานค้าง เพราะ `--hard` เขียนทับไฟล์ใน Working Directory ด้วย

```bash
git status
git reset --hard HEAD~1
ls
git log --oneline --graph --all -3
```

**ตรวจผล** `main` ถอยแล้วและไม่มี `many.py` แต่ commit นั้นไม่หาย เพราะ `many-letters` ยังชี้อยู่

> ต้องสร้าง branch **ก่อน** `--hard` เสมอ ถ้าสลับลำดับ จะไม่มี branch ใดชี้ commit นั้น

**ทบทวนทฤษฎี** [สไลด์หน้า 13 ขั้น 5–7](../Week04_Git_Slides.html#13.5)

## 5. ทิ้งงานด้วย --hard แล้วกู้คืนด้วย git reflog

**สถานการณ์:** มินต้องการทิ้ง commit ทดลอง 1 ตัว แต่พิมพ์เลข 2 และขณะนั้นมีบรรทัดที่ยังไม่ได้ commit ค้างอยู่ด้วย

![1 ก่อน: main ชี้ T · 2 หลัง HEAD~2: main ถอยไป commit 12 · 3 หลังกู้คืน: main กลับมาที่ commit 13](images/lab2-graph5.png)

**ก. เตรียมงานสองแบบ: commit แล้ว และยังไม่ commit**

```bash
echo '00000 Temp' >> postcodes.txt
git add postcodes.txt
git commit -m "Add temp area"
echo '99999 Test' >> postcodes.txt
git status
```

`00000 Temp` อยู่ใน commit แล้ว ส่วน `99999 Test` อยู่ใน Working Directory เท่านั้น

**ข. ทิ้งงาน แต่ถอยเกินไปหนึ่ง commit**

```bash
git reset --hard HEAD~2
git status
git log --oneline -2
```

`Add temp area` หายไปตามที่ตั้งใจ แต่ `Count areas in check` ซึ่งเป็นงานที่ต้องการ หายไปด้วย

**ค. ดูว่า HEAD เคยอยู่ที่ใด**

`git reflog` บันทึกทุกครั้งที่ `HEAD` ย้าย บรรทัดบนสุดคือล่าสุด

```bash
git reflog -5
```

ให้หารหัสของ `Count areas in check` ในตัวอย่างนี้คือ `{{Count areas in check}}` รหัสเดียวกันขึ้น**สองบรรทัด**

| บรรทัด | เกิดจาก |
|---|---|
| `HEAD@{4}` `commit: Count areas in check` | ตอนสร้าง commit อ่านข้อความแล้วรู้ทันที |
| `HEAD@{2}` `reset: moving to HEAD~1` | ตอนถอย `main` กลับมาที่ commit นี้ในขั้น 4 |

**ง. พา main กลับไปที่ commit นั้น**

ใช้รหัสจากหน้าจอของคุณ

```bash
git reset --hard {{Count areas in check}}
git log --oneline -3
python check.py
```

`Count areas in check` กลับมา และ `check.py` นับได้ 9 เขต

**จ. งานใดกู้คืนได้ งานใดกู้คืนไม่ได้**

commit ที่ทิ้งไปแล้วยังเปิดดูได้ ให้ใช้รหัสของ `Add temp area` จากผลของ `git reflog` ในขั้น 5ค บนเครื่องของคุณ

```bash
git show --oneline {{Add temp area}}
```

พบ `00000 Temp` แต่ไม่พบ `99999 Test` เพราะ Git ไม่เคยเก็บบรรทัดนั้นไว้ใน commit ใด

![ก้องเดินตามรอยเท้าจากสมุด git reflog ไปพบกล่องที่เคย commit ส่วนกระดาษที่ยังไม่ commit ปลิวออกนอกหน้าต่าง มินคว้าไว้ไม่ทัน](images/lab2-reflog.jpg)

**ตรวจผล** งานที่**เคย commit** กู้คืนได้ด้วย `git reflog` ส่วนงานที่**ไม่เคย commit** ซึ่งถูก `--hard` เขียนทับ จะกู้คืนด้วยวิธีนี้ไม่ได้

> `git reflog` อยู่ในเครื่องเราเท่านั้น ไม่ได้ส่งขึ้น GitHub

**ทบทวนทฤษฎี** [สไลด์หน้า 13 ขั้น 1–4](../Week04_Git_Slides.html#13) และ [หน้า 14 ขั้น 5–8](../Week04_Git_Slides.html#14.5)

## โจทย์ฝึก

ทำสองข้อนี้**ตามลำดับ** เพราะข้อ 2 ทิ้ง commit ที่สร้างในข้อ 1

**ข้อ 1** พิมพ์สามคำสั่งนี้ก่อน เพื่อสร้าง commit ที่สะกดข้อความผิด

```bash
echo '10100 Pom Prap' >> postcodes.txt
git add postcodes.txt
git commit -m "Add areaa"
```

ไฟล์ถูกต้องแล้ว แต่ข้อความต้องเป็น `Add Pom Prap` จะแก้ข้อความอย่างไร

<details><summary>ดูเฉลย</summary>

```bash
git reset --soft HEAD~1
git commit -m "Add Pom Prap"
git log --oneline -2
```

`--soft` เก็บงานไว้ใน Staging Area จึง `git commit` ใหม่ด้วยข้อความที่ถูกต้องได้ทันที

</details>

**ข้อ 2** ไม่ต้องการเขตจากข้อ 1 แล้ว ทั้ง commit และเนื้อหา ต้องใช้คำสั่งใด

<details><summary>ดูเฉลย</summary>

ตรวจก่อนว่า commit ล่าสุดคือ `Add Pom Prap` และไม่มีงานค้าง ถ้าไม่ใช่ **อย่าใช้ `--hard`**

```bash
git status
git log --oneline -1
git reset --hard HEAD~1
git log --oneline -1
```

`--hard` ทิ้งทั้ง commit และการแก้ไขในไฟล์ commit ล่าสุดต้องกลับเป็น `Count areas in check`

</details>

## สรุป

- ต้องการแก้ข้อความ เพิ่มไฟล์ หรือรวม commit → `git reset --soft` แล้ว commit ใหม่
- ต้องการแยก commit → `git reset` ไม่ระบุตัวเลือก แล้ว `git add` ทีละเรื่อง
- ต้องการทิ้งทั้งหมด → `git status` ก่อน แล้ว `git reset --hard`
- ทิ้งผิด → ค้นรหัสจาก `git reflog` ได้เฉพาะงานที่เคย commit
- ใช้กับ commit ที่**ยังไม่ได้ push** เท่านั้น

[LAB 3 · ยกเลิก commit ที่ push แล้วด้วย git revert →](../02_LAB3/README.md)
