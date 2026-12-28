# Week 03 · Branch, Merge และ Pull Request ในงาน ML

มินอยากลองปรับโมเดลให้ดีขึ้น แต่ก้องต้องใช้โมเดลตัวเดิมทำงานทุกวัน จะทดลองอย่างไรไม่ให้งานของก้องพัง และเมื่อสองคนแก้ไฟล์เดียวกันจะรวมงานกันอย่างไร

![มินกับก้องทำงานพร้อมกันคนละเส้นแล้วกลับมารวมกัน](assets/cover.png)

## วัตถุประสงค์

เมื่อจบสัปดาห์นี้ ผู้เรียนจะสามารถ

1. อธิบาย branch และ HEAD แล้วสร้างและสลับ branch ได้ (LAB 1)
2. เปลี่ยนชื่อและลบ branch โดยเลือก `-d` หรือ `-D` ได้ถูกต้อง (LAB 2)
3. รวมงานด้วย `git merge` และแยกได้ว่าเป็น fast-forward หรือ merge commit (LAB 3)
4. แก้ conflict โดยใช้ผลของโมเดลช่วยตัดสิน (LAB 4)
5. ส่งงานให้เพื่อนตรวจด้วย Pull Request บน GitHub (LAB 5)

เปิดสไลด์ทฤษฎี [Week03_Git_Slides.html](Week03_Git_Slides.html) ในเบราว์เซอร์ ใช้ลูกศรซ้ายขวาเปลี่ยนหน้า (หน้าที่มีแถบ “ขั้น” จะเพิ่มภาพทีละขั้นก่อนไปหน้าถัดไป) กด `O` ดูสารบัญ กด `N` ดูคำอธิบายผู้สอน และคลิกภาพเพื่อขยาย

## เรียนตามลำดับนี้

โจทย์เดียวตลอดสัปดาห์: โมเดล KNN แยกไวน์ 3 ชนิด (ข้อมูล Wine ที่มากับ scikit-learn 178 แถว) ทุก LAB ทำต่อกันในโฟลเดอร์ `/workspace/wine-lab` ของ `devtools`

| ทฤษฎี (สไลด์) | เดินตาม LAB (สไลด์) | คู่มือลงมือทำ | ขั้น | เรื่อง | Accuracy บน `main` เมื่อจบ |
|---|---|---|---|---|---|
| [2–7](Week03_Git_Slides.html#2) | [10–13](Week03_Git_Slides.html#10) | [LAB 1](00_LAB1/README.md) | 8 | สร้าง branch และดูว่า HEAD อยู่ที่ไหน | 0.722 |
| [15–16](Week03_Git_Slides.html#15) | [17–21](Week03_Git_Slides.html#17) | [LAB 2](01_LAB2/README.md) | 9 | เปลี่ยนชื่อและลบ branch | 0.722 |
| [23–25](Week03_Git_Slides.html#23) | [26–30](Week03_Git_Slides.html#26) | [LAB 3](02_LAB3/README.md) | 7 | รวมงานด้วย git merge สองแบบ | 0.944 |
| [32–34](Week03_Git_Slides.html#32) | [35–39](Week03_Git_Slides.html#35) | [LAB 4](03_LAB4/README.md) | 7 | แก้ conflict | 0.981 |
| [41–43](Week03_Git_Slides.html#41) | [44–51](Week03_Git_Slides.html#44) | [LAB 5](04_LAB5/README.md) | 9 | Pull Request บน GitHub | 0.981 พร้อม confusion matrix |

ทุก LAB มีทฤษฎีนำก่อนเสมอ และมีหน้ากั้นบอกว่าขึ้น LAB ใหม่ เริ่มจากสไลด์ [หน้า 1–8](Week03_Git_Slides.html#1) ซึ่งเล่าเรื่อง commit, branch, HEAD และรวมคำสั่งทั้งหมดไว้ที่หน้า 8 จากนั้นอ่านทฤษฎีของแต่ละ LAB แล้วจึงลงมือทำ ทำตามลำดับ LAB 1 → 5 เพราะแต่ละ LAB เริ่มจากผลของ LAB ก่อนหน้า ทฤษฎีใช้โปรเจกต์ตัวอย่างในสไลด์ ส่วนใน LAB คุณสร้าง `wine-lab` ของตัวเอง

ทุก LAB เริ่มด้วยการล็อกอินเข้า `devtools` จาก Windows PowerShell

```powershell
ssh -p 2222 root@localhost
```

ในสไลด์ของ LAB เลขในวงกลมคือเลขขั้นในคู่มือ ทุกขั้นที่พิมพ์คำสั่งมี GIF และ**ผลรันจริง**ให้เทียบ รหัส commit ของคุณจะต่างจากในคู่มือ ให้เทียบข้อความและลำดับแทน

> ถ้าทำพลาดจนไม่รู้ว่าอยู่ตรงไหน ให้พิมพ์ `git status` กับ `git log --oneline --graph --all` ก่อนเสมอ ถ้าอยากเริ่มใหม่ทั้งหมด ให้เปลี่ยนชื่อโฟลเดอร์เดิมเก็บไว้ด้วย `mv /workspace/wine-lab /workspace/wine-lab-old` แล้วเริ่ม LAB 1 อีกครั้ง

## แนวคิดหลักของสัปดาห์

### Branch คือป้าย HEAD คือตำแหน่งของเรา

commit แต่ละตัวจำ commit ก่อนหน้า (parent) ต่อกันเป็นประวัติ ลูกศรในกราฟของบทนี้เรียงตามเวลา จาก commit เก่าทางซ้ายไป commit ใหม่ทางขวา **branch** เป็นแค่ป้ายที่ชี้ไปยัง commit หนึ่งตัว การสร้าง branch จึงเร็วและไม่คัดลอกไฟล์ ส่วน **HEAD** บอกว่าเราอยู่ที่ branch ไหน

![commit ใหม่เลื่อนเฉพาะ branch ที่ HEAD ชี้อยู่](00_LAB1/images/lab1-07-graph-v2.png)

<a id="commands"></a>

### แผนที่คำสั่งของสัปดาห์นี้

**ดู สร้าง และสลับ branch** · เก้าคำสั่งนี้ใช้ทุกวัน จำแค่ว่าคำสั่งไหน**ย้าย HEAD**

| คำสั่ง | ทำอะไร | ตัวอย่างใน wine-lab | ฝึกใน |
|---|---|---|---|
| `git branch` | ดูรายชื่อ branch ในเครื่องทั้งหมด `*` คือ branch ที่เราอยู่ปัจจุบัน | `git branch` | LAB 1 ขั้น 4 |
| `git branch ชื่อ` | สร้าง branch ใหม่ โดยยังไม่ย้ายไป branch นั้น | `git branch add-scaling` | LAB 1 ขั้น 5 |
| `git branch -v` | ดูว่าแต่ละ branch ชี้ commit ไหน | `git branch -v` | LAB 1 ขั้น 5 |
| `git switch ชื่อ` | ย้าย HEAD ไป branch นั้น | `git switch add-scaling` | LAB 1 ขั้น 6 |
| `git checkout ชื่อ` | คำสั่งแบบเก่า มีผลเหมือน `git switch ชื่อ` | `git checkout main` | LAB 1 ขั้น 8 |
| `git switch -c ชื่อ` | สร้าง branch ใหม่ตามชื่อที่ตั้ง แล้วย้ายไป branch นั้น | `git switch -c experiment` | LAB 2 ขั้น 3 |
| `git log` | ดูประวัติแบบละเอียดของ branch ที่เราอยู่ปัจจุบัน | `git log` | ลองเพิ่มได้ทุก LAB |
| `git log --oneline` | ย่อประวัติเหลือ commit ละ 1 บรรทัด | `git log --oneline` | LAB 1 ขั้น 3 |
| `git log --oneline --graph --all` | ดูประวัติของทุก branch เป็นกราฟ | `git log --oneline --graph --all` | LAB 2 ขั้น 8 |

**เปลี่ยนชื่อและลบ branch** · `-d` ตัวเล็กไม่ลบงานที่ยังไม่ได้ merge ส่วน `-D` ตัวใหญ่ลบทันที

| คำสั่ง | ทำอะไร | ตัวอย่างใน wine-lab | ฝึกใน |
|---|---|---|---|
| `git branch -m ใหม่` | เปลี่ยนชื่อ branch ที่เราอยู่ปัจจุบัน | `git branch -m k101` | LAB 2 ขั้น 5 |
| `git branch -m เก่า ใหม่` | เปลี่ยนชื่อ branch อื่น โดยไม่ต้องย้ายไป branch นั้น | `git branch -m k101 k101-bad` | LAB 2 ขั้น 7 |
| `git branch -d ชื่อ` | ลบ branch ที่ merge แล้ว ถ้ายังไม่ merge จะไม่ลบ | `git branch -d idea` | LAB 2 ขั้น 2 |
| `git branch -D ชื่อ` | ลบ branch นั้นทันที แม้ยังไม่ได้ merge | `git branch -D k101-bad` | LAB 2 ขั้น 9 |

**รวมงานและแก้ conflict** · ยืนที่ branch ปลายทางก่อนเสมอ แล้วค่อยสั่ง `git merge`

| คำสั่ง | ทำอะไร | ตัวอย่างใน wine-lab | ฝึกใน |
|---|---|---|---|
| `git merge ชื่อ` | รวม branch นั้นเข้า branch ที่เราอยู่ปัจจุบัน | `git merge add-scaling` | LAB 3 ขั้น 2 |
| กด `Ctrl+X` | ออกจากหน้าจอ nano ที่ Git เปิดตอนสร้าง merge commit | หลังสั่ง `git merge check-data` | LAB 3 ขั้น 6 |
| `git merge --abort` | ยกเลิก merge แล้วกลับไปสภาพก่อนสั่ง | `git merge --abort` | LAB 4 ขั้น 5 |
| `git add` แล้ว `git commit` | บอก Git ว่าแก้ conflict เสร็จแล้ว | `git add params.json` | LAB 4 ขั้น 6 |

**ทำงานกับเพื่อนผ่าน GitHub** · push ส่งขึ้น · pull รับลง · ระหว่างนั้นคือ Pull Request

| คำสั่ง | ทำอะไร | ตัวอย่างใน wine-lab | ฝึกใน |
|---|---|---|---|
| `git remote add origin URL` | ผูกโฟลเดอร์กับ repo บน GitHub | ใช้ URL ของ `wine-lab` | LAB 5 ขั้น 2 |
| `git push -u origin ชื่อ` | ส่ง branch ขึ้น GitHub | `git push -u origin add-report` | LAB 5 ขั้น 4 |
| `git pull` | รับงานใหม่แล้วรวมเข้าเครื่องเรา | `git pull` | LAB 5 ขั้น 8 |
| `git fetch --prune` | ล้างชื่อ `origin/...` ของ branch ที่ถูกลบบน GitHub แล้ว | `git fetch --prune` | LAB 5 ขั้น 9 |

### Git ช่วยงาน ML ตรงไหน

| เรื่องในงาน ML | ทำด้วย Git |
|---|---|
| ลองโมเดลใหม่โดยรุ่นที่ใช้อยู่ไม่พัง | หนึ่งการทดลองต่อหนึ่ง branch |
| ผลแย่กว่าเดิม | ไม่ merge แล้วลบ branch |
| ผลดีกว่าเดิม | merge เข้า `main` แล้วรันซ้ำ |
| สองคนตั้ง hyperparameter ไม่ตรงกัน | แก้ conflict โดยดูคะแนน |
| ให้เพื่อนตรวจก่อนใช้จริง | Pull Request |

<a id="exercise"></a>

## แบบฝึกหัดท้ายบท

ทำต่อใน `/workspace/wine-lab` หลังจบ LAB 5 โดยเริ่มจาก `main` ลองทำเองก่อนเปิดเฉลย

1. สร้าง branch `test-k` แล้วสลับไปในคำสั่งเดียว จากนั้นเปลี่ยนชื่อเป็น `k9`
2. ตั้ง `k` เป็น 9 รัน แล้ว commit ด้วยข้อความ `Try k=9`
3. กลับไป `main` เทียบคะแนน แล้วตัดสินใจว่าจะ merge หรือลบ `k9`
4. `README.md` ยังเขียนคะแนนเก่า ให้เขียนทับทั้งไฟล์ด้วย `>` ให้เหลือบรรทัดเดียว บน branch `fix-readme` เป็น `# Wine KNN: accuracy 0.981 (k=15)` และบน `main` เป็น `# Wine KNN: best k is 15` แล้ว merge ให้เกิด conflict
5. แก้ conflict ให้เหลือบรรทัดเดียวที่มีข้อมูลของ**ทั้งสองฝั่ง** commit แล้วลบ branch

<details><summary>เฉลยข้อ 1–2</summary>

```bash
cd /workspace/wine-lab
git switch -c test-k
git branch -m k9
git branch
```

```text
$ git switch -c test-k
Switched to a new branch 'test-k'
$ git branch -m k9
$ git branch
* k9
  main
```

```bash
echo '{"k": 9}' > params.json
python train.py
git add params.json
git commit -m "Try k=9"
```

```text
$ echo '{"k": 9}' > params.json
$ python train.py
k=9 Accuracy: 0.963
[[18  0  0]
 [ 0 19  2]
 [ 0  0 15]]
$ git add params.json
$ git commit -m "Try k=9"
[k9 b741bfd] Try k=9
 1 file changed, 1 insertion(+), 1 deletion(-)
```

</details>

<details><summary>เฉลยข้อ 3</summary>

```bash
git switch main
python train.py
git branch -D k9
```

```text
$ git switch main
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
$ python train.py
k=15 Accuracy: 0.981
[[18  0  0]
 [ 0 20  1]
 [ 0  0 15]]
$ git branch -D k9
Deleted branch k9 (was b741bfd).
```

`k=9` ได้ 0.963 ต่ำกว่า `main` ที่ได้ 0.981 จึงไม่ merge และต้องใช้ `-D` เพราะ commit `Try k=9` ยังไม่ได้รวม

</details>

<details><summary>เฉลยข้อ 4–5</summary>

```bash
git switch -c fix-readme
echo '# Wine KNN: accuracy 0.981 (k=15)' > README.md
git add README.md
git commit -m "Update accuracy in README"
git switch main
echo '# Wine KNN: best k is 15' > README.md
git add README.md
git commit -m "Note best k in README"
git merge fix-readme
cat README.md
```

```text
$ git switch -c fix-readme
Switched to a new branch 'fix-readme'
$ echo '# Wine KNN: accuracy 0.981 (k=15)' > README.md
$ git add README.md
$ git commit -m "Update accuracy in README"
[fix-readme 6f0f2f5] Update accuracy in README
 1 file changed, 1 insertion(+), 3 deletions(-)
$ git switch main
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
$ echo '# Wine KNN: best k is 15' > README.md
$ git add README.md
$ git commit -m "Note best k in README"
[main f35577d] Note best k in README
 1 file changed, 1 insertion(+), 3 deletions(-)
$ git merge fix-readme
Auto-merging README.md
CONFLICT (content): Merge conflict in README.md
Automatic merge failed; fix conflicts and then commit the result.
$ cat README.md
<<<<<<< HEAD
# Wine KNN: best k is 15
=======
# Wine KNN: accuracy 0.981 (k=15)
>>>>>>> fix-readme
```

```bash
echo '# Wine KNN: best k is 15, accuracy 0.981' > README.md
git add README.md
git commit -m "Merge fix-readme"
git branch -d fix-readme
git log --oneline --graph
git branch
```

```text
$ echo '# Wine KNN: best k is 15, accuracy 0.981' > README.md
$ git add README.md
$ git commit -m "Merge fix-readme"
[main 664c743] Merge fix-readme
$ git branch -d fix-readme
Deleted branch fix-readme (was 6f0f2f5).
$ git log --oneline --graph
*   664c743 (HEAD -> main) Merge fix-readme
|\
| * 6f0f2f5 Update accuracy in README
* | f35577d Note best k in README
|/
*   c8d931c (origin/main, origin/HEAD) Merge pull request #1 from OWNER/add-report
|\
| * 5244c52 Add confusion matrix
|/
*   9f42869 Merge min-k15, keep k=15
|\
| * b4d2507 Set k to 15
| * 5115ab0 Try k=11
* | f5fa487 Set k to 75
|/
*   1c4f5b7 Merge branch 'check-data'
|\
| * dae8c15 Check class balance
| * eef02e3 Check missing values
* | 6d1d3f2 Record accuracy 0.944
* | 9fcdcc9 Add requirements
|/
* 1e4d36b Explain scaling
* 609d509 Scale features
* c1a07d4 Add README
* dcda060 Add KNN baseline
* 1c940b2 Load wine data
$ git branch
* main
```

conflict ไม่จำเป็นต้องเลือกฝั่งเดียว ข้อนี้รวมข้อมูลของทั้งสองฝั่งไว้ในบรรทัดเดียว

</details>

## อ่านต่อ

- [Pro Git · Git Branching](https://git-scm.com/book/en/v2/Git-Branching-Branches-in-a-Nutshell)
- [git switch](https://git-scm.com/docs/git-switch) · [git branch](https://git-scm.com/docs/git-branch) · [git merge](https://git-scm.com/docs/git-merge)
- [GitHub · About pull requests](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests)
