# 🎓 Jattarin.Web — ICT Portfolio & Cloud Database System

เว็บไซต์พอร์ตโฟลิโอ Single-Page สำหรับนักศึกษา **สาขาเทคโนโลยีสารสนเทศและการสื่อสาร (ICT)** ของ **เจตริน จันร์สวาท (Jattarin Jansawad)** พัฒนาด้วย **HTML5, Tailwind CSS, Vanilla JavaScript** พร้อมระบบฐานข้อมูล **Database (Cloudflare D1 & SQLite)** และ Serverless API

---

## 🌐 รายละเอียดโดเมน & ฐานข้อมูล (Domain & Database Specs)

| รายการ | การตั้งค่า / ค่าคอนฟิก | รายละเอียด |
| :--- | :--- | :--- |
| **Domain บน Cloudflare** | **`https://jattarin-web.pages.dev`** | โดเมนสาธารณะฟรีบน Cloudflare Pages มี SSL/HTTPS และเปิดใช้งานได้ทั่วโลกทันที |
| **Local Domain (ทดสอบในเครื่อง)** | **`http://jattarin.web:8080`** | จำลองโดเมนเสมือนบนเครื่องคอมพิวเตอร์ผ่าน Windows hosts file |
| **Cloud Database** | **Cloudflare D1 (Serverless SQL)** | ฐานข้อมูล Edge SQL Database ฟรีของ Cloudflare ทำงานร่วมกับ Pages Function |
| **Local Database** | **SQLite (`portfolio.db`)** | ฐานข้อมูล Local รันผ่าน `server.py` บันทึกฟอร์มติดต่อทันทีโดยไม่ต้องต่อเน็ต |

---

## 📂 โครงสร้างไฟล์ในโปรเจกต์

```text
ict-portfolio/
├── index.html              # เว็บไซต์หน้าเดียวสไตล์ Glassmorphism ของ Jattarin
├── server.py               # Local Python Server พร้อมระบบจำลองโดเมน & SQLite API
├── schema.sql              # คำสั่งสร้างตารางฐานข้อมูล contacts และ visitors
├── portfolio.db            # ไฟล์ฐานข้อมูล SQLite (สร้างอัตโนมัติ)
├── functions/
│   └── api/
│       └── contact.js      # Cloudflare Pages Function รองรับ Cloudflare D1 Database
└── README.md               # คู่มือการใช้งานและการ Deploy
```

---

## ☁️ วิธีการ Upload ขึ้น Cloudflare Pages (ขั้นตอนละเอียดยิบใน 1 นาที)

เนื่องจากหน้าเว็บเป็นระบบ Static + Cloudflare Pages Functions คุณสามารถอัปโหลดขึ้น **Cloudflare** ได้ฟรี 100% โดยไม่ต้องติดตั้งโปรแกรมใดๆ เพิ่มเติม:

### ขั้นตอนที่ 1: อัปโหลดเว็บไซต์
1. สมัคร/เข้าสู่ระบบที่ [Cloudflare Dashboard (dash.cloudflare.com)](https://dash.cloudflare.com/)
2. ที่แถบเมนูด้านซ้าย เลือก **Workers & Pages**
3. คลิกปุ่ม **Create application** -> เลือกแท็บ **Pages** -> เลือก **Upload assets**
4. ตั้งชื่อ Project Name: **`jattarin-web`** *(ระบบจะกำหนด URL ให้เป็น `https://jattarin-web.pages.dev` อัตโนมัติ)*
5. ลากโฟลเดอร์ `ict-portfolio` มาวางในกรอบอัปโหลด
6. คลิก **Deploy site** เว็บไซต์ของคุณจะออนไลน์สู่สายตาคนทั้งโลกทันทีพร้อม HTTPS ฟรี!

---

### ขั้นตอนที่ 2: สร้างและเชื่อมต่อ Cloudflare D1 Database (ฐานข้อมูล)
1. ในหน้า Cloudflare Dashboard ไปที่เมนู **Workers & Pages** -> คลิกที่หัวข้อ **D1 SQL Database**
2. คลิกปุ่ม **Create database** -> เลือก **Dashboard** -> ตั้งชื่อ Database: `portfolio-db` แล้วกด Create
3. เข้าไปที่ Database `portfolio-db` -> เลือกแท็บ **Console**
4. คัดลอกโค้ด SQL จากไฟล์ [schema.sql](file:///C:/Users/User/.gemini/antigravity/scratch/ict-portfolio/schema.sql) วางลงในช่องแล้วกด **Execute** เพื่อสร้างตาราง `contacts`
5. เชื่อมต่อฐานข้อมูลเข้ากับเว็บ:
   - กลับไปที่ **Workers & Pages** -> คลิกที่โปรเจกต์ **`jattarin-web`**
   - ไปที่แท็บ **Settings** -> เลื่อนลงมาที่หัวข้อ **Bindings**
   - คลิก **Add** -> เลือก **D1 database binding**
   - ตั้งชื่อ **Variable name**: `DB` *(ต้องพิมพ์ตัวพิมพ์ใหญ่ตรงตามนี้)*
   - เลือก **D1 database**: `portfolio-db`
   - คลิก **Save and deploy**

เมื่อทำเสร็จสิ้น ทุกข้อความที่ผู้ว่าจ้างกรอกผ่านฟอร์ม Contact จะถูกบันทึกลง Cloudflare D1 ทันที และสามารถเปิดดูผ่าน Cloudflare Console ได้ตลอดเวลา!

---

## 💻 วิธีการรันและทดสอบระบบ Database ในเครื่อง (Local Run)

คุณสามารถทดสอบส่งข้อความและบันทึกลง Database จริงได้ทันทีผ่าน Python ที่ติดตั้งอยู่ในเครื่อง:

```powershell
cd C:\Users\User\.gemini\antigravity\scratch\ict-portfolio
python server.py
```

* เปิดเข้าชมหน้าเว็บ: `http://localhost:8080`
* เปิดดูข้อมูลที่บันทึกลง Database (JSON API): `http://localhost:8080/api/contact`

---

## 🌐 วิธีจำลองโดเมน `jattarin.web` ในเครื่องคอมพิวเตอร์ของคุณ

หากต้องการพิมพ์ใน Browser ว่า `http://jattarin.web:8080` แล้วเปิดเข้าเว็บได้ทันที:
1. เปิดโปรแกรม **Notepad** ด้วยสิทธิ์ **Run as Administrator**
2. เปิดไฟล์ `C:\Windows\System32\drivers\etc\hosts`
3. เพิ่มบรรทัดนี้ลงไปท้ายไฟล์:
   ```text
   127.0.0.1   jattarin.web
   ```
4. กด Save บันทึกไฟล์ จากนั้นเมื่อรัน `python server.py` คุณจะสามารถเข้าเว็บผ่าน `http://jattarin.web:8080` ได้ทันที!

---

## 📬 ช่องทางการติดต่อเจ้าของพอร์ตโฟลิโอ (Contact Information)

* 📧 **Email:** [jattarin.jan@spumail.net](mailto:jattarin.jan@spumail.net)
* 📞 **Phone:** 098-098-5753
* 🐙 **GitHub:** [https://github.com/jattarinjan-byte](https://github.com/jattarinjan-byte)
* 💼 **LinkedIn:** [https://www.linkedin.com/in/jattarin-jansawadb0a66382](https://www.linkedin.com/in/jattarin-jansawadb0a66382)
* 💬 **Discord:** [https://discord.com/users/568860689297571894](https://discord.com/users/568860689297571894)

