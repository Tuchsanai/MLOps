# 📘 Machine Learning Operations (MLOps)

<table align="center">
  <tr>
    <td align="center">
      <a href="https://github.com/Tuchsanai/MLOps"><img src="images/qr_github_repo.png" alt="QR code ไปยัง github.com/Tuchsanai/MLOps" width="220"></a>
      <br>
      📱 สแกนเพื่อเปิดหน้ารายวิชา
      <br>
      <a href="https://github.com/Tuchsanai/MLOps">github.com/Tuchsanai/MLOps</a>
    </td>
    <td align="center">
      <img src="images/qr_line_group.png" alt="QR code เข้ากลุ่ม LINE ของรายวิชา" width="220">
      <br>
      💬 สแกนเพื่อเข้ากลุ่ม LINE
      <br>
      ช่องทางติดต่อสื่อสารของรายวิชา
    </td>
  </tr>
</table>

## 📝 Course Description

กระบวนการทำเอ็มแอลอีอพ กระบวนการสร้างแบบจำลอง เช่น การนำเข้าข้อมูล การสอนแบบจำลอง การเตรียมแบบจำลองเพื่อสำหรับนำไปใช้งาน กระบวนการสำหรับการนำแบบจำลองไปใช้งาน เช่น การทดสอบโปรแกรม กระบวนการตรวจสอบแบบจำลอง เช่น การตรวจสอบแบบจำลอง การวิเคราะห์ประสิทธิภาพของแบบจำลอง การกำกับควบคุมการใช้แบบจำลอง MLOps Lifecycle, Build Pipeline: Data Ingestion, Model Training, Model Testing, Model Packaging and Registering, Deploy Pipeline: Application Testing, Monitoring Pipeline: Monitoring, Analysis, Governance.

---

## 🎯 Course Learning Outcomes (CLOs)

| CLO | รายละเอียด |
|-----|------------|
| **CLO1** | อธิบายแนวคิด MLOps Lifecycle และกระบวนการทำงานของ ML Pipeline ได้ |
| **CLO2** | ใช้ระบบควบคุมเวอร์ชัน (Git และ DVC) ในการจัดการโค้ดและข้อมูลของ ML Projects ได้ |
| **CLO3** | ออกแบบและสร้าง Build Pipeline สำหรับนำเข้าข้อมูล สอนแบบจำลอง และทดสอบแบบจำลองได้ |
| **CLO4** | บันทึกและจัดการ Experiment รวมถึงลงทะเบียนแบบจำลองด้วย MLflow ได้ |
| **CLO5** | สร้าง Container ด้วย Docker และพัฒนา REST API สำหรับ Deploy แบบจำลองได้ |
| **CLO6** | ตรวจสอบและวิเคราะห์ประสิทธิภาพของแบบจำลองที่ Deploy แล้วได้ |
| **CLO7** | ตรวจจับ Data Drift และ Model Drift เพื่อกำกับควบคุมการใช้แบบจำลองได้ |

---

## 📅 Course Content

| สัปดาห์ | เรื่อง | เอกสาร | สไลด์ |
|---|---|---|---|
| 01 | **ทฤษฎี:** บทนำ ภาพรวมของ MLOps และการเปลี่ยนผ่านสู่ยุค LLM และ AI Agent | [README](week01/00_theory/README.md) | [Week01.html](week01/00_theory/Week01.html) |
| 01 | **ปฏิบัติ:** คู่มือเตรียมสภาพแวดล้อมทดลองด้วย Docker และ VS Code (`devtools`) | [README](week01/01_Docker_VSCode_Setup/README.md) · [Devtool Container](week01/01_Docker_VSCode_Setup/00_Devtool_Container/readme.md) | [Docker_VSCode_Devtools_Slides.html](week01/01_Docker_VSCode_Setup/Docker_VSCode_Devtools_Slides.html) |
| 02 | **Git สำหรับงาน ML (1/3):** private repository, token, `clone`, `add`, `commit`, `push`, `diff`, `log`, `.gitignore` | [README](week02/README.md) | [Week02_Git_Slides.html](week02/Week02_Git_Slides.html) |
| 03 | **Git สำหรับงาน ML (2/3):** `branch`, `switch`, `merge`, conflict, pull request | [README](week03/README.md) | [Week03_Git_Slides.html](week03/Week03_Git_Slides.html) |
| 04 | **Git สำหรับงาน ML (3/3):** `restore`, `reset`, `revert`, `tag` | [README](week04/README.md) | [Week04_Git_Slides.html](week04/Week04_Git_Slides.html) |

🚧 สัปดาห์ถัดไปอยู่ระหว่างจัดทำ

---

## 🚀 Mini Project

โปรเจกต์ **End-to-End AI Application** ตั้งแต่การกำหนดโจทย์ พัฒนาโมเดล ไปจนถึงการ Deploy และ Monitoring

- 📄 รายละเอียด ข้อกำหนด (DSBA / AIT), เกณฑ์การประเมิน และ Deliverables: [01_MiniProject/readme.md](01_MiniProject/readme.md)

---

> 📦 เนื้อหาของปีที่แล้ว (2568) เก็บไว้ที่ [00_Archive_2568](00_Archive_2568/)
