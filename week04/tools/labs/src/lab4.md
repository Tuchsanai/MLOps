# LAB 4 · ตั้งชื่อรุ่นด้วย git tag แล้วแก้บั๊กในรุ่นเก่า

[← LAB 3](../02_LAB3/README.md) · [Week 04](../README.md)

## วัตถุประสงค์

โปรแกรมพร้อมส่งให้ไปรษณีย์ใช้แล้ว ทีมจึงตั้งชื่อรุ่นนี้ว่า `v1.0` ต่อมามินทำงานรุ่นถัดไปอยู่ ไปรษณีย์แจ้งว่าชื่อเขตหนึ่งสะกดผิดใน `v1.0` มินต้องพักงานที่ค้าง กลับไปแก้รุ่นที่ลูกค้าใช้ แล้วกลับมาทำงานเดิมต่อ

![มินผูกป้าย v1.0 กับกล่อง ก้องถือกล่องที่ติดป้าย v1.0.1](images/lab4-scene.png)

เมื่อจบแล็บ ผู้เรียนจะสามารถ

1. ตั้งชื่อรุ่นด้วย `git tag` ทั้งรุ่นปัจจุบันและรุ่นเก่า แล้วส่งขึ้น GitHub
2. พักงานที่ค้างไว้ด้วย `git stash` แล้วเอากลับมา
3. ย้าย HEAD ไปรุ่นเก่า แล้ว commit ต่อจากตรงนั้นได้ถูกวิธี
4. ออกรุ่นแก้ไข `v1.0.1` และนำการแก้กลับเข้า `main`

## ทฤษฎีที่ใช้ในแล็บนี้

**tag** คือป้ายชื่อที่ติดกับ commit หนึ่งตัวแล้ว**ไม่เลื่อน** ต่างจาก branch ที่เลื่อนตาม commit ใหม่ จึงเหมาะกับการตั้งชื่อรุ่นที่ส่งมอบแล้ว

| เลขใน `v1.0.1` | เพิ่มเมื่อ |
|---|---|
| ตัวแรก `1` | เปลี่ยนจนของเดิมใช้ต่อไม่ได้ |
| ตัวกลาง `0` | เพิ่มความสามารถใหม่ |
| ตัวท้าย `1` | แก้บั๊ก |

**จะ commit ต่อจากรุ่นเก่าต้องทำอย่างไร** เมื่อย้าย HEAD ไปรุ่นเก่า HEAD จะชี้ commit โดยตรง ไม่ผ่านชื่อ branch (detached HEAD) ถ้า commit ตรงนั้นเลย จะไม่มีชื่อไหนจำ commit ใหม่ไว้

| อยากทำอะไร | คำสั่ง | ฝึกในขั้น |
|---|---|---|
| ไปดูรุ่นเก่าเฉย ๆ | `git switch --detach v1.0` แล้วกลับด้วย `git switch main` | 5 |
| ทำงานต่อจากรุ่นเก่า | `git switch -c ชื่อใหม่` **ก่อน** แล้วค่อย commit | 6 |

## ภาพรวมของแล็บ

![ภาพรวม LAB 4 แบ่งเป็น 5 ส่วน: 1 เริ่มแล็บ · 2 ตั้งชื่อรุ่น · 3 ลูกค้าแจ้งบั๊ก · 4 แก้แล้วออกรุ่น · 5 กลับ main](images/lab4-overview.png)

ภาพแบ่งงานเป็น 5 ส่วน ให้เดินตามถนนตามเลข 1–5 คู่มือนี้แบ่งงานในภาพเป็น 7 ขั้น ทำต่อในโฟลเดอร์ `/workspace/digit-lab` จาก LAB 3

| ส่วนในภาพ | ทำอะไร | ทำในขั้น |
|---|---|---|
| 1 · เริ่มแล็บ | ล็อกอินผ่าน SSH แล้วเข้าโฟลเดอร์ `digit-lab` | เริ่มแล็บ |
| 2 · ตั้งชื่อรุ่น | ติด `v1.0` และ `v0.1` เทียบสองรุ่น แล้วส่ง tag | 1–3 |
| 3 · ลูกค้าแจ้งบั๊ก | มีงานค้างอยู่ จึงพักด้วย `git stash` แล้วไปที่ `v1.0` | 4–5 |
| 4 · แก้แล้วออกรุ่น | สร้าง branch จากรุ่นเก่า แก้ แล้วติด `v1.0.1` | 6 |
| 5 · กลับ main | นำการแก้เข้า `main` แล้วเอางานที่พักไว้กลับมา | 7 |

## เริ่มแล็บ · ล็อกอินเข้า devtools

เปิด **Windows PowerShell** แล้วพิมพ์คำสั่งนี้ (ถ้าหน้าต่าง SSH จาก LAB 3 ยังเปิดอยู่ ใช้ต่อได้เลย)

```powershell
ssh -p 2222 root@localhost
```

ใส่รหัสผ่าน `passwd` เมื่อเห็น `root@devtools` แปลว่าเข้ามาแล้ว คำสั่งต่อจากนี้พิมพ์ใน devtools ทั้งหมด

## 1. ตั้งชื่อรุ่นที่จะส่งมอบ

**ก. ตรวจก่อนตั้งชื่อ**

```bash
cd /workspace/digit-lab
git status
python reader.py
python check.py
```

ต้องไม่มีงานค้าง และโปรแกรมต้องทำงานถูก จึงจะเรียกว่าเป็นรุ่นที่พร้อมส่ง

**ข. ติดป้าย v1.0**

`-a` เก็บชื่อคนติดและวันที่ไว้ด้วย ส่วน `-m` คือข้อความอธิบายรุ่น

```bash
git tag -a v1.0 -m "First version for the post office"
git log --oneline -2
```

`tag: v1.0` ขึ้นอยู่ข้าง `main` ที่ commit เดียวกัน

**ค. ติดป้ายย้อนหลังให้รุ่นของก้อง**

ใส่รหัส commit ต่อท้าย รหัสนี้เป็นของก้อง จึงตรงกันทุกเครื่อง

```bash
git tag -a v0.1 -m "Version from Kong" {{Explain how to run}}
git tag -n
```

`git tag -n` แสดงรายชื่อรุ่นพร้อมข้อความ

## 2. เทียบสองรุ่น

**ก. จาก v0.1 ถึง v1.0 มีอะไรเพิ่ม**

`v0.1..v1.0` แปลว่า commit ที่อยู่ใน `v1.0` แต่ยังไม่อยู่ใน `v0.1`

```bash
git log --oneline v0.1..v1.0
git diff --stat v0.1 v1.0
```

มีชื่อรุ่นแล้วไม่ต้องจำรหัส ใช้สองบรรทัดนี้ตอบทีมได้ว่ารุ่นใหม่ต่างจากเดิมตรงไหน

## 3. ส่ง tag ขึ้น GitHub

**ก. git push ปกติไม่ส่ง tag**

<!-- github -->
```bash
git push
git push origin --tags
```

บรรทัดแรกบอกว่าไม่มีอะไรใหม่ ต้องใส่ `--tags` จึงจะส่งป้ายทั้งหมด หรือส่งทีละป้ายด้วย `git push origin v1.0`

**ข. ก้องรับ tag**

<!-- github -->
```bash
cd /workspace/kong/digit-lab
git pull
git tag
```

## 4. ทำงานรุ่นถัดไป แล้วลูกค้าแจ้งบั๊ก

**ก. มินทำงานต่อบน main**

```bash
cd /workspace/digit-lab
echo '10240 Bang Kapi' >> postcodes.txt
git add postcodes.txt
git commit -m "Add Bang Kapi"
git log --oneline -2
```

`main` เลื่อนไปแล้ว แต่ `v1.0` **อยู่ที่เดิม**

**ข. กำลังแก้ไฟล์ค้างอยู่ แล้วต้องไปดู v1.0**

ไปรษณีย์แจ้งว่า `10140` ใน `v1.0` สะกดผิด แต่มินเพิ่งเพิ่มเขตใหม่และยังไม่ได้ commit

```bash
echo '10150 Bang Khun Thian' >> postcodes.txt
git switch --detach v1.0
```

Git **ไม่ยอมให้ย้าย** เพราะ `postcodes.txt` ที่แก้ค้างไว้จะถูกเขียนทับ และแนะนำให้ commit หรือ stash ก่อน

**ค. พักงานไว้ด้วย git stash**

```bash
git stash
git status
git stash list
```

โฟลเดอร์สะอาดแล้ว ส่วนงานที่ค้างถูกเก็บไว้ที่ `stash@{0}`

## 5. ย้าย HEAD ไปรุ่นที่ลูกค้าใช้

**ก. ไปที่ v1.0 แล้วดูบั๊ก**

`grep` ค้นหาบรรทัดที่มีข้อความที่ระบุ

```bash
git switch --detach v1.0
git status
grep 10140 postcodes.txt
```

`HEAD detached at v1.0` แปลว่าเราไม่ได้อยู่บน branch ไหน และชื่อเขตที่ถูกคือ `Thung Khru`

## 6. commit ต่อจากรุ่นเก่า

**ก. สร้าง branch ก่อน**

ถ้า commit ตรงนี้เลย จะไม่มีชื่อไหนจำ commit ใหม่ไว้ จึงต้องสร้าง branch ก่อน

```bash
git switch -c fix-v1.0
git status
```

ตอนนี้ขึ้น `On branch fix-v1.0` แล้ว commit ต่อได้ตามปกติ

**ข. แก้ชื่อเขต แล้ว commit**

`sed -i 's/เดิม/ใหม่/' ไฟล์` แทนที่ข้อความในไฟล์

```bash
sed -i 's/Thung Kru/Thung Khru/' postcodes.txt
git diff
git add postcodes.txt
git commit -m "Fix name of Thung Khru"
```

**ค. ออกรุ่น v1.0.1**

```bash
git tag -a v1.0.1 -m "Fix name of Thung Khru"
git tag -n
git log --oneline --graph main fix-v1.0 -4
```

รุ่นแก้ไขแตกออกจาก `v1.0` โดยไม่มีงานรุ่นถัดไปอย่าง `Bang Kapi` ปนไปด้วย

## 7. นำการแก้กลับ main แล้วทำงานต่อ

**ก. main ยังมีบั๊กเดิมอยู่**

```bash
git switch main
grep 10140 postcodes.txt
```

แก้แค่ใน `v1.0.1` ยังไม่พอ ถ้าไม่นำกลับมา รุ่นถัดไปจะสะกดผิดอีก

**ข. merge การแก้เข้า main**

ใช้ `git merge` แบบ Week 03 Git จะเปิด nano ให้ดูข้อความ

```bash
git merge fix-v1.0
```

**ค. กด Ctrl+X เพื่อใช้ข้อความนี้**

<!-- key Ctrl+X -->

**ง. เอางานที่พักไว้กลับมา**

```bash
git stash pop
git diff
```

บรรทัด `Bang Khun Thian` ที่ค้างไว้กลับมาแล้ว และ `Thung Khru` ก็สะกดถูก

**จ. ทำงานเดิมให้จบ**

```bash
git add postcodes.txt
git commit -m "Add Bang Khun Thian"
git branch -d fix-v1.0
git log --oneline --graph -6
```

**ฉ. ส่งทั้ง main และรุ่นใหม่**

<!-- github -->
```bash
git push origin main v1.0.1
```

**ช. ตรวจครั้งสุดท้าย**

```bash
python check.py
python reader.py
git tag
```

**ตรวจผล** มี 3 รุ่น คือ `v0.1` `v1.0` `v1.0.1` ส่วน `main` มี 13 เขต อ่านถูกและผิด 5 ตัว

## โจทย์ฝึก

**ข้อ 1** ถ้าย้ายไป `v1.0` แล้วเผลอ commit โดยไม่ได้สร้าง branch จากนั้นย้ายกลับ `main` แล้ว จะเก็บ commit นั้นไว้ได้อย่างไร

<details><summary>ดูเฉลย</summary>

```bash
git switch --detach v1.0
echo 'Open: Mon-Fri' >> README.md
git add README.md
git commit -m "Add opening days"
git switch main
git branch keep-days {{Add opening days}}
git log --oneline -2 keep-days
git branch -D keep-days
```

ตอนย้ายออก Git เตือนว่ากำลังทิ้ง 1 commit และบอกรหัสไว้ให้ ใช้ `git branch ชื่อ รหัส` ตั้งชื่อให้ commit นั้น (บรรทัดสุดท้ายลบทิ้งเพราะเป็นแค่การฝึก)

</details>

**ข้อ 2** ไฟล์ใหม่ที่ยังไม่เคย `add` จะถูก `git stash` พักไปด้วยไหม

<details><summary>ดูเฉลย</summary>

```bash
echo 'idea' > idea.txt
git stash
ls
git stash -u
ls
git stash pop
rm idea.txt
```

ไม่ถูกพัก ต้องใส่ `-u` จึงจะพักไฟล์ใหม่ด้วย

</details>

## สรุป

- รุ่นที่ส่งมอบแล้ว → `git tag -a` และต้องส่งด้วย `git push origin --tags`
- มีงานค้างแต่ต้องย้าย HEAD → `git stash` แล้วกลับมา `git stash pop`
- จะ commit ต่อจากรุ่นเก่า → `git switch -c` สร้าง branch ก่อนเสมอ
- แก้รุ่นเก่าแล้ว อย่าลืม merge กลับเข้า `main`

tag จำได้ว่า**โค้ด**รุ่นนั้นเป็นอย่างไร แต่ยังไม่ได้เก็บข้อมูลและไฟล์โมเดล ซึ่งเป็นเรื่องของ DVC และ MLflow ในสัปดาห์ถัดไป

กลับไปที่ [Week 04](../README.md)
