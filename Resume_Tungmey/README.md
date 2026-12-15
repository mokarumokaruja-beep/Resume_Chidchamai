# Resume_Tungmey

เรซูเม่ของ **ชิดชะไม ชะนะมาร (Chidchamai Chanamarn)**: Senior IT Application Support
เก็บทุกอย่างที่ต้องใช้สร้างเว็บเรซูเม่และไฟล์ PDF ไว้ที่เดียว ไม่มีไฟล์ซ้ำ

| ลิงก์ | URL |
|---|---|
| เว็บเรซูเม่ (2 ภาษา, GitHub Pages) | https://mokarumokaruja-beep.github.io/Resume_Chidchamai/ |
| PDF ภาษาอังกฤษ | https://mokarumokaruja-beep.github.io/Resume_Chidchamai/Resume_Tungmey/pdf/Resume_Chidchamai_Chanamarn_EN.pdf |
| PDF ภาษาไทย | https://mokarumokaruja-beep.github.io/Resume_Chidchamai/Resume_Tungmey/pdf/Resume_Chidchamai_Chanamarn_TH.pdf |
| GitHub repo | https://github.com/mokarumokaruja-beep/Resume_Chidchamai |
| Hikari StressCare | https://mokarumokaruja-beep.github.io/hikari-stresscare/ |

ไฟล์ `index.html` ที่ราก repo (นอกโฟลเดอร์นี้) พาผู้เข้าชมไปที่ `Resume_Tungmey/web/` อัตโนมัติ
จึงใช้ลิงก์สั้น `.../Resume_Chidchamai/` ได้

## โครงสร้างโฟลเดอร์

```
Resume_Tungmey/
├── README.md            ไฟล์นี้
├── .gitignore           กันไม่ให้เอกสารเงินเดือน/หนังสือรับรองหลุดขึ้น GitHub
├── data/
│   └── resume.json      ข้อมูลเรซูเม่ทั้งหมด ไทย + อังกฤษ (แก้ข้อมูลที่ไฟล์นี้ที่เดียว)
├── scripts/
│   ├── build.py         สร้าง web/index.html และ pdf/*.pdf จาก resume.json
│   ├── template.html    หน้าตาเว็บ (ธีมขาว-น้ำเงิน, ปุ่มสลับภาษา)
│   └── icons.svg        ไอคอน SVG ที่เว็บใช้
├── web/                 ไฟล์เว็บที่พร้อมเผยแพร่
│   ├── index.html       สร้างจาก build.py (ไม่ต้องแก้ด้วยมือ)
│   ├── dashboard.html   แดชบอร์ดโปรเจกต์จบ Data Analytics (RetailCo)
│   └── img/             รูปโปรไฟล์ ใบรับรอง 11 ใบ และภาพหน้าเว็บ Hikari
└── pdf/
    ├── Resume_Chidchamai_Chanamarn_EN.pdf
    └── Resume_Chidchamai_Chanamarn_TH.pdf
```

สิ่งที่ **ไม่** เก็บไว้ที่นี่ (เพราะซ้ำหรือเป็นข้อมูลส่วนตัว): สลิปเงินเดือน, หนังสือรับรองการทำงาน (มีเงินเดือน),
ไฟล์ใบรับรองต้นฉบับ (เว็บใช้ไฟล์ .jpg ใน `web/img` แทนแล้ว), เรซูเม่เวอร์ชันเก่า

## แก้ข้อมูลแล้วสร้างใหม่

1. แก้ `data/resume.json` (ทุกข้อความมี `en` และ `th`)
2. รัน `python3 scripts/build.py` (ต้องมี Google Chrome สำหรับทำ PDF) หรือ `python3 scripts/build.py --web` เพื่อทำเฉพาะเว็บ
3. อัปโหลดไฟล์ที่เปลี่ยน (`data/`, `web/index.html`, `pdf/`) ขึ้น GitHub ทับของเดิม แล้วรอ 1–2 นาทีให้ GitHub Pages อัปเดต

กติกา: ห้ามตัดเนื้อหาประสบการณ์ ห้ามแต่งหน้าที่งานที่ไม่ได้ทำ ห้ามใส่เงินเดือน

## วิธีเอาขึ้น GitHub

### แบบ A: ผ่านหน้าเว็บ ไม่ต้องใช้คำสั่ง
1. เข้า https://github.com/new
2. Repository name: `Resume_Tungmey` เลือก **Public** (จำเป็นถ้าจะเปิดเว็บด้วย GitHub Pages แบบฟรี) แล้วกด **Create repository**
3. ในหน้า repo ใหม่ กดลิงก์ **uploading an existing file**
4. ลากไฟล์และโฟลเดอร์ทั้งหมดใน `Resume_Tungmey` ไปวาง (รวม `.gitignore` ถ้ามองไม่เห็นไฟล์ซ่อน: Mac กด Cmd+Shift+. / Windows เปิด View → Hidden items)
5. ใส่ข้อความ commit เช่น `Add resume` แล้วกด **Commit changes**

### แบบ B: ใช้ Git ในเครื่อง
```bash
cd Resume_Tungmey
git init
git add .
git commit -m "Add resume web app, PDFs and data"
git branch -M main
git remote add origin https://github.com/<ชื่อบัญชี>/Resume_Tungmey.git
git push -u origin main
```
(สร้าง repo ที่ github.com/new ก่อน โดยไม่ติ๊กเพิ่ม README)

### อัปเดตครั้งต่อไป
```bash
git add .
git commit -m "Update resume"
git push
```

### เปิดเว็บด้วย GitHub Pages (ทำครั้งเดียว)
1. เข้า repo → **Settings** → เมนูซ้าย **Pages**
2. Source: **Deploy from a branch** → Branch: **main** โฟลเดอร์ **/(root)** → **Save**
3. รอ 1–2 นาที ลิงก์จะขึ้นด้านบนหน้า Pages: https://mokarumokaruja-beep.github.io/Resume_Chidchamai/

หมายเหตุ: repo นี้เป็น Public ทุกคนเห็นเบอร์โทร อีเมล และที่อยู่ที่อยู่ในเรซูเม่ได้ (เหมือนเว็บเรซูเม่)
ห้ามอัปโหลดสลิปเงินเดือนหรือหนังสือรับรองการทำงานขึ้น repo นี้
