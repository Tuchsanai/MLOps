# LAB 2 · โคลน Private repository ลงใน devtools

[← LAB 1](../00_LAB1/README.md) · [Week 02](../README.md) · [สไลด์หน้า 36–45](../Week02_Git_Slides.html#36)

**โจทย์** ใช้ `git clone` ผ่าน HTTPS โคลน Private repository ชื่อ `complaint-urgency` ของคุณจาก GitHub ลงใน `/workspace` ของคอนเทนเนอร์ `devtools` ด้วยสองวิธี แล้วตรวจว่า commit ล่าสุดของทั้งสองโฟลเดอร์ตรงกับ GitHub

ถ้ามี repo และ PAT พร้อมแล้ว [เริ่มที่ Windows PowerShell](#clone) ได้เลย ถ้าเปิดสไลด์ในเบราว์เซอร์ [หน้า 44](../Week02_Git_Slides.html#44) มี 5 คลิปสำหรับวิธีที่ 1 และ [หน้า 45](../Week02_Git_Slides.html#45) มี 5 คลิปสำหรับวิธีที่ 2 กด **ถัดไป** เพื่อเล่นตอนต่อไป

<a id="repo"></a>

## LAB 2 ก · สร้าง Private repository บน GitHub · [หน้า 36–38](../Week02_Git_Slides.html#38)

### 1. สร้าง complaint-urgency

![สร้าง repository แบบ Private และเปิด Add README](images/lab2-01.gif)

คัดลอกชื่อนี้ไปใส่ในช่อง **Repository name**

```text
complaint-urgency
```

ที่ [New repository](https://github.com/new) เลือกบัญชีของคุณเป็น **Owner** แล้วตั้งค่าดังนี้

| ช่อง | ค่าที่เลือก |
|---|---|
| Repository name | `complaint-urgency` |
| Visibility | **Private** |
| Add README | **On** เพื่อให้มี commit แรก |
| Add .gitignore และ Add license | **No .gitignore** และ **No license** |

กด **Create repository** หากมี repo นี้แล้ว ให้เปิดของเดิมโดยไม่ต้องสร้างซ้ำ

### 2. หา URL สำหรับโคลน

![ตรวจป้าย Private และเปิด Code เพื่อดู HTTPS URL](images/lab2-02.gif)

ตัวอย่าง URL สำหรับโคลน ให้แทน `OWNER` ด้วยชื่อบัญชีของคุณ

```text
https://github.com/OWNER/complaint-urgency.git
```

ตรวจป้าย **Private** และไฟล์ `README.md` บนสาขา `main` แล้วเปิด **Code → Local → HTTPS** คัดลอก URL ที่ลงท้ายด้วย `.git` เก็บหน้านี้ไว้เทียบรหัส commit ในขั้นสุดท้าย

<a id="pat"></a>
<a id="classic-menu"></a>

## LAB 2 ข · สร้าง Personal Access Token · [สาธิตหน้า 43](../Week02_Git_Slides.html#43)

### 3. เลือกประเภท PAT และกำหนดสิทธิ์

ใช้ PAT แทนรหัสผ่านเมื่อ Git ถาม **Password** บัญชีต้องมีสิทธิ์อ่าน repo นี้อยู่แล้ว

- **Fine-grained** เลือกเฉพาะ `complaint-urgency` และตั้ง **Contents → Read-only** ก็พอสำหรับการโคลน
- **Tokens (classic)** ภาพตัวอย่างใช้บัญชีฝึก เลือก **Settings → Developer settings → Personal access tokens → Tokens (classic) → Generate new token (classic)** ตั้ง Note เป็น `devtools-mlops` อายุ 30 วัน และเลือก `repo` ซึ่งครอบคลุมหลาย repo ในบัญชี

> [!CAUTION]
> หยุดแชร์จอและปิดการบันทึกก่อนสร้างหรือวาง PAT เก็บไว้ในตัวจัดการรหัสผ่าน ห้ามพิมพ์ค่า PAT จริงลงในคำสั่งหรือไฟล์งาน

<details>
<summary>ดูขั้นตอน Classic บน GitHub ตั้งแต่เมนูบัญชีจนถึงปุ่ม Generate token</summary>

![ขั้นตอนสร้าง Classic PAT จากหน้าจอ GitHub](images/lab2-03.gif)

คัดลอกชื่อนี้ไปใส่ในช่อง **Note**

```text
devtools-mlops
```

กด **Generate token** แล้วเก็บค่าทันที เพราะ GitHub จะแสดงเพียงครั้งเดียว จากนั้นกลับไปคัดลอก URL ในขั้น 2 อีกครั้ง

</details>

<a id="clone"></a>

## LAB 2 ค.1 · กรอก Username และ PAT เมื่อ Git ถาม · [หน้า 44](../Week02_Git_Slides.html#44)

### 4. เข้า devtools ผ่าน SSH

![เข้า devtools ด้วย SSH จาก Windows PowerShell](images/lab2-04.gif)

เมื่อ `devtools` ทำงานอยู่ เปิด **Windows PowerShell** แล้วใช้คำสั่งตาม Week 01

```powershell
ssh -p 2222 root@localhost
```

หากยืนยันเครื่องครั้งแรก ให้ตรวจลายนิ้วมือก่อนตอบ `yes` เมื่อถาม `password:` ให้พิมพ์รหัส **SSH ของ devtools** แล้วกด Enter ระหว่างพิมพ์จะไม่เห็นตัวอักษร เมื่อเห็น `root@devtools` ให้พิมพ์ต่อในหน้าต่างเดิม

### 5. เข้าโฟลเดอร์ที่จะใช้โคลน

![เข้า /workspace และตรวจตำแหน่งด้วย pwd](images/lab2-05.gif)

```bash
cd /workspace
pwd
```

ตรวจว่า `pwd` แสดง `/workspace` ถ้ามีโฟลเดอร์ `complaint-urgency` ที่โคลนไว้แล้ว ให้ข้ามไปตรวจในขั้น 7 โดยไม่ลบงานเดิม

<a id="https-clone"></a>

### 6. วิธีที่ 1 · ใช้ URL จาก GitHub แล้วกรอก Username และ PAT

![โคลน Private repository ผ่าน HTTPS ใน devtools โดยไม่แสดงรหัสผ่าน](images/lab2-06.gif)

พิมพ์ `git clone` เว้นวรรค แล้ววาง URL จากขั้น 2 หรือแทน `OWNER` ด้วยชื่อเจ้าของ repo ในคำสั่งนี้

```bash
git clone https://github.com/OWNER/complaint-urgency.git
```

เมื่อ Git ถาม **Username** ให้พิมพ์ชื่อบัญชี GitHub ของคุณ เมื่อถาม **Password** ให้วาง **PAT** แล้วกด Enter รอจน Git ทำงานเสร็จและเห็น prompt อีกครั้ง ถ้า Git จำข้อมูลยืนยันตัวตนไว้แล้วอาจไม่ถามซ้ำ

<a id="help"></a>

ถ้าเห็น `Repository not found` ให้ตรวจ URL และสิทธิ์ของบัญชี ถ้าเห็น `Authentication failed` ให้ตรวจวันหมดอายุและสิทธิ์ของ PAT

### 7. ตรวจสถานะด้วย git status

![เข้า complaint-urgency แล้วตรวจสาขาและสถานะ](images/lab2-07.gif)

```bash
cd /workspace/complaint-urgency
git status
```

ควรเห็น `On branch main` และ `nothing to commit, working tree clean`

### 8. เทียบ commit กับ GitHub

![ตรวจรหัส commit ด้วย git log --oneline](images/lab2-08.gif)

```bash
git log --oneline
```

จดรหัส commit ล่าสุดไว้เทียบกับวิธีที่ 2 ในคลิปคือ `90fd812` รหัสของคุณอาจต่างออกไป

<a id="clone-pat"></a>

## LAB 2 ค.2 · ส่ง PAT ใน URL ของ git clone · [หน้า 45](../Week02_Git_Slides.html#45)

### เริ่มจาก Windows PowerShell เหมือนหน้า 44

ถ้าอยู่ใน devtools แล้ว ให้ข้ามไปที่ `cd /workspace` ได้เลย

![เข้า devtools ผ่าน SSH และใส่รหัสผ่านของคอนเทนเนอร์](images/lab2-04.gif)

```powershell
ssh -p 2222 root@localhost
```

เมื่อถาม Password ให้พิมพ์รหัส SSH จาก Week 01 แล้วกด Enter รอจนเห็น `root@devtools`

![เข้า /workspace แล้วใช้ pwd ตรวจตำแหน่ง](images/lab2-05.gif)

```bash
cd /workspace
pwd
```

### สูตรสำหรับโคลนผ่าน HTTPS โดยส่ง PAT ไปกับ URL

```bash
git clone https://username:YOUR_TOKEN@github.com/username/repo.git
```

ชื่อก่อน `:` คือบัญชีที่ใช้โคลน ส่วนชื่อหลัง `github.com/` คือเจ้าของ repo ตัวอย่างใช้ `Tuchsanai` ทั้งสองตำแหน่ง

> [!IMPORTANT]
> คลิปที่ 3–5 ใช้สภาพแวดล้อมฝึกที่ตั้งค่า Git ให้ส่งคำขอไปยังเซิร์ฟเวอร์ HTTPS จำลองใน devtools แม้ URL บนจอจะแสดง github.com ก็ตาม `XXXXXXXX` เป็นโทเคนฝึก ใช้เข้า GitHub จริงไม่ได้ หากทำกับบัญชีจริงให้ใช้วิธีที่ 1 เพราะโทเคนใน URL อาจติดในประวัติคำสั่ง รายการโปรเซส และไฟล์ `.git/config`

### 9. แยกโฟลเดอร์สำหรับวิธีที่ 2

![สร้างโฟลเดอร์ pat-lab และเข้าไปในโฟลเดอร์](images/lab2-09.gif)

```bash
mkdir -p pat-lab
cd pat-lab
```

### 10. โคลนด้วย URL ที่มีโทเคนฝึก

![ใช้ XXXXXXXX แทนโทเคนแล้วเปลี่ยน URL ของ origin](images/lab2-10.gif)

ตัวอย่างคำสั่งในคลิปสำหรับเซิร์ฟเวอร์ฝึก

```bash
git clone https://Tuchsanai:XXXXXXXX@github.com/Tuchsanai/complaint-urgency.git
```

เมื่อโคลนสำเร็จให้เข้าโฟลเดอร์ แล้วเปลี่ยน URL ของ `origin` กลับเป็น HTTPS ปกติ

```bash
cd complaint-urgency
git remote set-url origin https://github.com/Tuchsanai/complaint-urgency.git
```

### 11. ตรวจผลเทียบกับวิธีที่ 1

![ตรวจสถานะและ commit ล่าสุด](images/lab2-11.gif)

```bash
git status
git log --oneline -1
```

**จบ LAB 2** เมื่อทั้งสองโฟลเดอร์แสดง `working tree clean` และรหัส commit ล่าสุดตรงกัน ในคลิปคือ `90fd812`

[← LAB 1](../00_LAB1/README.md) · [Week 02](../README.md) · [LAB 3 →](../02_LAB3/README.md)
