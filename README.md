# pstack-mirrors

Mirror ของ [pstack official ใน `cursor/plugins`](https://github.com/cursor/plugins/tree/main/pstack)

- [`pstack/`](pstack/) คือ snapshot ตรงจากต้นทาง รวม `skills/`, เอกสาร และ `LICENSE` ไม่แก้ไฟล์ในโฟลเดอร์นี้โดยตรง
- [คู่มือภาษาไทยสำหรับ Codex / Orca](pstack%20guide.md) อยู่แยกจาก snapshot และไม่ถูกเขียนทับตอนซิงก์ คู่มือนี้อธิบายชุด Codex mirror เดิมด้วย จึงไม่ควรถือว่าทุกขั้นใช้กับ official snapshot ได้โดยไม่ปรับ
- Branch `upstream` เก็บ snapshot เดิมจาก `backnotprop/pstack` ไว้เป็นข้อมูลอ้างอิง ไม่ใช่แหล่งซิงก์อีกต่อไป

## ซิงก์อัตโนมัติ

GitHub Actions ตรวจต้นทางทุกวันที่ 02:23 UTC (09:23 เวลาไทย) หรือกด **Actions → Sync official pstack → Run workflow** ได้เอง ถ้าเปลี่ยนเฉพาะปลั๊กอินอื่นใน `cursor/plugins` จะไม่สร้าง commit ใหม่ แต่เมื่อ `pstack/` เปลี่ยน ระบบจะสร้าง commit บน `main` พร้อมลิงก์ไปยัง commit ต้นทาง และตรวจว่า Git tree ตรงทุกไฟล์ก่อน push โดยไม่รันโค้ดจากต้นทาง

การซิงก์ repo นี้ไม่อัปเดต skills ที่ติดตั้งบนเครื่องหรือสร้าง adapter เพิ่มสำหรับ Codex, OMP หรือ Antigravity
