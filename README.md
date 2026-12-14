# pstack-mirrors

pstack สำหรับหลาย harness จาก repo เดียว โดยยังซิงก์ตรงจาก [Cursor official](https://github.com/cursor/plugins/tree/main/pstack)

- **[`skills/`](skills/)** — ชุดพร้อมลงหลาย harness มี Codex metadata และการปรับจาก [`backnotprop/pstack` ที่ `dc4938d`](https://github.com/backnotprop/pstack/tree/dc4938dcef15a2b1417cc5457a2e3a5b1bdade37) เป็นฐาน อ่าน [วิธีลง Codex, OMP, Claude Code และ Antigravity](harness/install.md)
- **[`pstack/`](pstack/)** — snapshot official ตรงต้นทาง รวมไฟล์ `LICENSE` ไม่รวมการปรับข้าม harness
- **[คู่มือภาษาไทย](pstack%20guide.md)** — แนวทางใช้ pstack กับ Codex / Orca

Repo เป็น Private: clone ด้วยบัญชีที่มีสิทธิ์ แล้วเลือกลงโฟลเดอร์ `skills/` จาก clone ไม่ต้อง expose repo เป็น Public

สำหรับ Codex/OMP มี [global updater](harness/install.md#global-updates-for-codex-and-omp) ที่ติดตาม skills ของ repo นี้ และย้ายตัวที่ถูกลบจากต้นทางไปไว้ใน backup โดยไม่แตะ skills อื่น

## Auto-sync

GitHub Actions เช็ก official ทุกวันประมาณ 09:23 เวลาไทย หรือกด **Actions → Sync official pstack → Run workflow** เมื่อ `pstack/` เปลี่ยน ระบบอัปเดตสำเนา official ก่อน แล้วรวม diff ของ official เข้ากับชุด portable โดยรักษาการปรับสำหรับแต่ละ harness ไว้ ถ้า merge ขัดกัน ระบบจะรายงานใน Actions และเก็บชุด portable ที่ใช้ได้ล่าสุดไว้ โดยไม่บล็อกสำเนา official

`.pstack-portable-base` บันทึก Git tree ของ official ที่ชุด portable ตามทันล่าสุด ส่วน branch `upstream` เป็น archive ของชุด `backnotprop/pstack` ที่ใช้เป็นฐานเพียงครั้งแรก การอัปเดตรอบถัดไปดึงจาก Cursor official โดยตรง ไม่ได้คอยซิงก์การปรับใหม่จาก `backnotprop` และไม่แก้ skills ที่ลงบนเครื่อง
