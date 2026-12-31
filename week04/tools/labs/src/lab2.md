# LAB 2 · จัด commit ให้เรียบร้อยก่อนส่งด้วย git reset

[← LAB 1](../00_LAB1/README.md) · [Week 04](../README.md) · [LAB 3 →](../02_LAB3/README.md)

## วัตถุประสงค์

คราวนี้งานที่พลาด**อยู่ใน commit แล้ว** มินลืมไฟล์ แบ่ง commit ยิบย่อย ปนสองเรื่องไว้ด้วยกัน และ commit ผิด branch ทุกอย่างยังอยู่ในเครื่อง ยังไม่ได้ส่งให้ใคร จึงถอยกลับมาจัดใหม่ได้ด้วย `git reset`

![มินรวมการ์ด wip สามใบลงในกล่องเดียว ก้องยกนิ้วให้](images/lab2-scene.png)

เมื่อจบแล็บ ผู้เรียนจะสามารถ

1. ถอย commit โดยเก็บงานไว้ด้วย `--soft` เพื่อแก้หรือรวม commit
2. แยก commit ที่ปนกันหลายเรื่องออกจากกัน
3. ย้าย commit ที่อยู่ผิด branch
4. ทิ้ง commit ด้วย `--hard` และตามกลับมาได้ด้วย `git reflog`

## ทฤษฎีที่ใช้ในแล็บนี้

`git reset` ย้าย**ป้าย branch** ที่เราอยู่ถอยหลังไปหา commit เก่า commit ที่ถูกข้ามจะหลุดจากประวัติ ต่างจาก `git switch --detach` ที่ย้ายแค่ HEAD ไปดู แล้วป้าย branch อยู่ที่เดิม

งานใน commit ที่ถูกข้ามไปอยู่ที่ไหน ขึ้นกับตัวเลือก

| คำสั่ง | ประวัติ | staging | ไฟล์ในโฟลเดอร์ | ใช้เมื่อ | ฝึกในขั้น |
|---|---|---|---|---|---|
| `git reset --soft HEAD~1` | ถอย | งานยังรออยู่ | ไม่เปลี่ยน | แก้หรือรวม commit | 1–2 |
| `git reset HEAD~1` | ถอย | ว่าง | ไม่เปลี่ยน | แยก commit | 3 |
| `git reset --hard HEAD~1` | ถอย | ว่าง | กลับเป็นรุ่นเก่า | ทิ้งงานนั้น | 4–5 |

`HEAD~1` คือถอยหนึ่ง commit ส่วน `HEAD~3` คือถอยสาม commit

> ⚠️ ใช้ `git reset` กับ commit ที่**ยังไม่ได้ push** เท่านั้น ถ้าส่งให้ทีมแล้วให้ใช้ `git revert` ใน LAB 3

## ภาพรวมของแล็บ

![ภาพรวม LAB 2 แบ่งเป็น 5 ส่วน: 1 เริ่มแล็บ · 2 เก็บงานไว้ · 3 แยก commit · 4 อยู่ผิด branch · 5 ตามงานกลับ](images/lab2-overview.png)

ภาพแบ่งงานเป็น 5 ส่วน ให้เดินตามถนนตามเลข 1–5 คู่มือนี้แบ่งงานในภาพเป็น 5 ขั้น ทำต่อในโฟลเดอร์ `/workspace/digit-lab` จาก LAB 1

| ส่วนในภาพ | ทำอะไร | ทำในขั้น |
|---|---|---|
| 1 · เริ่มแล็บ | ล็อกอินผ่าน SSH แล้วเข้าโฟลเดอร์ `digit-lab` | เริ่มแล็บ |
| 2 · เก็บงานไว้ | เติมไฟล์ที่ลืม และรวม 3 commit เป็นอันเดียว | 1–2 |
| 3 · แยก commit | แยก commit ที่ปนสองเรื่อง | 3 |
| 4 · อยู่ผิด branch | ย้าย commit จาก `main` ไป branch ใหม่ | 4 |
| 5 · ตามงานกลับ | ถอยเกินไปหนึ่งก้าว แล้วกู้ด้วย `git reflog` | 5 |

## เริ่มแล็บ · ล็อกอินเข้า devtools

เปิด **Windows PowerShell** แล้วพิมพ์คำสั่งนี้ (ถ้าหน้าต่าง SSH จาก LAB 1 ยังเปิดอยู่ ใช้ต่อได้เลย)

```powershell
ssh -p 2222 root@localhost
```

ใส่รหัสผ่าน `passwd` เมื่อเห็น `root@devtools` แปลว่าเข้ามาแล้ว คำสั่งต่อจากนี้พิมพ์ใน devtools ทั้งหมด

## 1. commit ลืมไฟล์

**ก. สร้างไฟล์ตรวจรหัส**

มินเขียน `check.py` ให้ตรวจว่ารหัสไปรษณีย์ทุกตัวมี 5 หลัก แล้วเพิ่มวิธีใช้ใน README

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

**ข. commit แบบรีบ**

มินเลือกแค่ `README.md` แล้ว commit

```bash
git add README.md
git commit -m "Add postcode check"
git status
```

`check.py` ยังอยู่ใต้ `Untracked files` แปลว่า commit ชื่อ `Add postcode check` ไม่มีไฟล์ตรวจอยู่ข้างใน ใครเอาไปใช้ก็รันไม่ได้

**ค. ถอย commit แต่เก็บงานไว้**

```bash
git reset --soft HEAD~1
git status
git log --oneline -2
```

commit หลุดจากประวัติแล้ว แต่ `README.md` ยังรออยู่ใน staging เหมือนก่อนสั่ง commit

**ง. เติมไฟล์ แล้ว commit ใหม่**

```bash
git add check.py
git commit -m "Add postcode check"
git show --stat --oneline HEAD
```

**ตรวจผล** commit ใหม่มีครบสองไฟล์ `git show --stat` บอกว่า commit นั้นแตะไฟล์อะไรบ้าง

## 2. รวม 3 commit ย่อยเป็นอันเดียว

**ก. บันทึกยิบย่อยระหว่างทำงาน**

มินเพิ่มเขตทีละหนึ่ง แล้ว commit ทุกครั้งด้วยข้อความที่อ่านไม่รู้เรื่อง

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

**ข. ถอย 3 ก้าว โดยเก็บงานทั้งหมด**

```bash
git reset --soft HEAD~3
git status
git log --oneline -1
```

`wip` ทั้งสามหายจากประวัติ แต่เขตทั้งสามยังรออยู่ใน staging

**ค. commit ครั้งเดียวด้วยข้อความที่ชัดเจน**

```bash
git commit -m "Add three more areas"
git log --oneline -2
```

`3 insertions(+)` แปลว่างานของทั้งสาม commit มารวมอยู่ในอันเดียว

## 3. แยก commit ที่ปนสองเรื่อง

**ก. commit สองเรื่องพร้อมกัน**

```bash
echo '10260 Bang Na' >> postcodes.txt
echo 'print(len(open("postcodes.txt").readlines()), "areas")' >> check.py
python check.py
git add .
git commit -m "Update"
git show --stat --oneline HEAD
```

`Update` มีทั้งการเพิ่มเขต และการแก้โปรแกรมตรวจ ถ้าวันหลังอยากย้อนแค่เรื่องเดียวจะทำไม่ได้

**ข. ถอยแบบไม่ใส่ตัวเลือก**

```bash
git reset HEAD~1
git status
```

คราวนี้ staging **ว่าง** ไฟล์ทั้งสองขึ้นเป็น `modified` แต่ยังไม่ถูกเลือก เราจึงเลือกใหม่ทีละไฟล์ได้

**ค. commit ทีละเรื่อง**

```bash
git add postcodes.txt
git commit -m "Add Bang Na"
git add check.py
git commit -m "Count areas in check"
git log --oneline -3
```

**ตรวจผล** จาก `Update` อันเดียว กลายเป็นสอง commit ที่อ่านแล้วรู้ว่าทำอะไร

## 4. commit ผิด branch

**ก. เผลอ commit งานทดลองบน main**

มินเริ่มงานใหม่ที่ยังไม่เสร็จ แต่ลืมสร้าง branch

```bash
echo '# read many letters at once' > many.py
git add many.py
git commit -m "Start reading many letters"
git log --oneline -2
```

**ข. ตั้งชื่อ branch ให้ commit นี้ก่อน**

`git branch ชื่อ` สร้างป้ายใหม่ที่ commit ปัจจุบัน โดยเรายังอยู่บน `main`

```bash
git branch many-letters
git log --oneline -2
```

ตอนนี้ `main` กับ `many-letters` ชี้ commit เดียวกัน

**ค. ถอย main กลับไปหนึ่งก้าว**

```bash
git reset --hard HEAD~1
ls
git log --oneline --graph --all -3
```

`main` ถอยแล้วและไม่มี `many.py` แต่ commit นั้นไม่หาย เพราะป้าย `many-letters` ยังชี้อยู่

> ต้องสร้าง branch **ก่อน** `--hard` เสมอ ถ้าสลับลำดับ commit จะไม่มีชื่อไหนจำไว้

## 5. ถอยเกินไป แล้วตามกลับมา

**ก. จะทิ้ง 1 commit แต่พิมพ์เลข 2**

```bash
echo '00000 Temp' >> postcodes.txt
git add postcodes.txt
git commit -m "Add temp area"
git reset --hard HEAD~2
git log --oneline -2
```

`Add temp area` หายไปตามที่ตั้งใจ แต่ `Count areas in check` ซึ่งเป็นงานดี หายไปด้วย

**ข. ดูว่า HEAD เคยอยู่ที่ไหนบ้าง**

`git reflog` จดทุกครั้งที่ HEAD ย้าย บรรทัดบนสุดคือล่าสุด

```bash
git reflog -5
```

มองหาข้อความ `Count areas in check` หรือรหัสที่ HEAD เคยอยู่ก่อนทำพลาด ในตัวอย่างนี้คือ `{{Count areas in check}}` ที่ `HEAD@{2}`

**ค. พา main กลับไปที่ commit นั้น**

ใช้รหัสจากหน้าจอของคุณ

```bash
git reset --hard {{Count areas in check}}
git log --oneline -3
python check.py
```

**ตรวจผล** `Count areas in check` กลับมา และ `check.py` นับได้ 9 เขต ส่วน `Add temp area` ไม่อยู่แล้ว

> `git reflog` ตามได้เฉพาะงานที่**เคย commit** งานที่ยังไม่ commit แล้วถูก `--hard` ทับจะหายถาวร และรายการนี้อยู่ในเครื่องเราเท่านั้น ไม่ได้ส่งขึ้น GitHub

## โจทย์ฝึก

**ข้อ 1** commit ล่าสุดสะกดข้อความผิดเป็น `Add areaa` แต่ไฟล์ถูกแล้ว จะแก้ข้อความอย่างไรด้วยคำสั่งที่เรียนในแล็บนี้

<details><summary>ดูเฉลย</summary>

```bash
echo '10100 Pom Prap' >> postcodes.txt
git add postcodes.txt
git commit -m "Add areaa"
git reset --soft HEAD~1
git commit -m "Add Pom Prap"
git log --oneline -2
```

`--soft` เก็บงานไว้ใน staging จึงสั่ง `git commit` ใหม่ด้วยข้อความที่ถูกได้ทันที

</details>

**ข้อ 2** ลองแล้วไม่อยากได้เขตจากข้อ 1 เลย ทั้ง commit และเนื้อหา ต้องใช้คำสั่งอะไร

<details><summary>ดูเฉลย</summary>

```bash
git reset --hard HEAD~1
git status
git log --oneline -1
```

`--hard` ทิ้งทั้ง commit และสิ่งที่แก้ในไฟล์

</details>

## สรุป

- อยากแก้หรือรวม commit → `git reset --soft` แล้ว commit ใหม่
- อยากแยก commit → `git reset` ไม่ใส่ตัวเลือก แล้ว `add` ทีละเรื่อง
- อยากทิ้งทั้งหมด → `git reset --hard` และถ้าทิ้งผิด ให้ดู `git reflog`
- ใช้กับงานที่**ยังไม่ได้ push** เท่านั้น

[LAB 3 · ย้อนงานที่ส่งให้ทีมแล้วด้วย git revert →](../02_LAB3/README.md)
