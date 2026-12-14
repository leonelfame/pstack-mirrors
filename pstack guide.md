# PSTACK CHEAT SHEET

อัปเดต: 14/12/2026 · คู่มือสำหรับ Codex CLI / Orca

- [Cursor official v0.15.51 (`aa9d1df`)](https://github.com/cursor/plugins/tree/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack)
- [Mirror สำหรับ Codex (`dc4938d`)](https://github.com/backnotprop/pstack/tree/dc4938dcef15a2b1417cc5457a2e3a5b1bdade37) — ซิงก์จาก official เวอร์ชันเดียวกัน แต่ปรับบางขั้นตอนให้ใช้กับเครื่องมืออื่นได้

**36 Main Skills + 24 Principles + 22 Playbooks** ตาม mirror ที่ตรวจแล้ว · Playbooks อยู่ใน `poteto-mode` ไม่นับเป็น skills เพิ่ม

## 0. QUICK START / RULES

- `$poteto-mode` = ตัวหลักใน Codex เลือก playbook และเรียกเฉพาะ skills ที่จำเป็น; เอกสาร Cursor ใช้ชื่อ `/poteto-mode`
- `poteto-help` = ช่วยเลือก skill แต่ไม่ได้ลงมือทำงาน
- `Main Skills` = เครื่องมือสำหรับทำงานเฉพาะด้าน
- `Principles` = กฎทางวิศวกรรมที่ควบคุมวิธีคิด
- `Playbooks` = Workflow ภายใน poteto-mode ไม่ใช่ skills แยก

**วิธีเลือกใช้**

- งานเล็ก / แก้จุดเดียว → Codex ปกติ
- งานเฉพาะทาง → เรียก Skill ตรง ๆ
- งานหลายขั้นตอนหรือเปลี่ยนระบบจริง → `$poteto-mode` พร้อมเป้าหมาย ขอบเขต และเกณฑ์ผ่าน
- ต้องการวิเคราะห์อย่างเดียว → `Use read-only investigation. Do not edit files, commit, push, or deploy.`
- ไม่รู้ใช้ตัวไหน → `$poteto-help`

**Flow ของ `$poteto-mode`**

```mermaid
flowchart TD
    A["ทวนเป้าหมาย ขอบเขต และเกณฑ์ผ่าน"] --> B["เลือก playbook และหลักการที่เกี่ยวข้อง"]
    B --> C["ตรวจหลักฐานหรือทดลองทางเลือกที่ยังไม่แน่ใจ"]
    C --> D{"งานนี้ให้เปลี่ยนระบบไหม?"}
    D -->|วิเคราะห์อย่างเดียว| E["สรุปข้อค้นพบพร้อมหลักฐาน"]
    D -->|ให้ลงมือแก้| F["แก้ให้เล็กที่สุดที่แก้ต้นเหตุได้"]
    F --> G{"ผลจริงผ่านเกณฑ์ไหม?"}
    G -->|ไม่ผ่าน| C
    G -->|ผ่าน| H["ส่งผลพร้อมสิ่งที่ตรวจแล้วและสิ่งที่ยังไม่ได้ตรวจ"]
```

ตัวอย่าง **กดบันทึกแล้วข้อมูลซ้ำ**: ใช้ `bug fix` แยกก่อนว่า UI ส่งสอง request หรือ backend เขียนซ้ำจาก request เดียว จากนั้นแก้ที่ต้นเหตุและทดสอบว่ากดซ้ำแล้วเกิดรายการเดียว ไม่ใช่แค่เช็กว่า build ผ่าน

---

## 1. MAIN SKILLS (36 ตัว)

### [Workflow / Setup]

- `poteto-mode` = ตัวหลัก เลือก workflow + skills อัตโนมัติ เหมาะกับงานใหญ่
- `poteto-help` = ช่วยเลือกว่าควรใช้ skill / playbook ไหน
- `setup-pstack` = ตั้งค่า model / reasoning / agents
- `sharpen` = ปรับโจทย์หรือ prompt ให้ลึกและคมขึ้น โดยยังไม่ลงมือทำ
- `reframe` = หาศัพท์เฉพาะที่ตรงกับปัญหา ยกตัวอย่างจากงานจริง แล้วเขียนโจทย์ใหม่โดยยังไม่ลงมือทำ
- `in-your-own-words` = ให้ AI ทวนความเข้าใจ requirement
- `figure-it-out` = ออกแบบ workflow ใหม่สำหรับงานที่ไม่มี playbook รองรับ

### [Code / Architecture]

- `how` = ไล่ code flow / dependencies / architecture
- `why` = หาเหตุผลว่าทำไมโค้ดเดิมเขียนแบบนี้
- `teach` = อธิบายระบบแบบสอนให้เข้าใจ (how + why)
- `architect` = ออกแบบ types / functions / modules ก่อน coding
- `blast-radius` = เช็คผลกระทบจากการแก้โค้ด / regression

### [Multi-Agent / Review]

- `arena` = หลาย agents แก้โจทย์เดียวกัน แล้วเลือกวิธีที่ดีที่สุด
- `swarm` = แบ่งหลายงานให้ agents ทำ parallel
- `interrogate` = ให้หลาย reviewers ตรวจ diff เพื่อหาจุดผิด

### [Testing / Verification]

- `tdd` = เขียน failing test → fix → refactor
- `benchmark-checklist` = ตรวจ benchmark / performance / metric
- `no-comments` = ลด comments ที่ไม่จำเป็น
- `typescript-best-practices` = ตรวจ TS types / type safety
- `create-verification-skill` = สร้าง skill ทดสอบระบบจริง / E2E
- `maintain-verification-skill` = อัปเดต verification skill เดิม
- `create-formal-verification-skill` = สร้างการพิสูจน์ correctness ด้วย formal methods
- `maintain-formal-verification-skill` = อัปเดต formal verification เดิม
- `statechart` = แสดง state/transition จากโมเดล TLA+ หรือวาดโครงสร้าง proof จาก Lean 4

### [Learning / Automation / Docs]

- `reflect` = สรุปบทเรียนหลังจบงาน เพื่อนำไปปรับปรุง workflow/skill
- `correct` = วิเคราะห์ AI ทำผิดซ้ำ แล้วสร้างวิธีป้องกัน
- `show-me-your-work` = บันทึก decision / evidence trail แบบ TSV
- `automate-me` = สร้าง custom workflow skill จากวิธีทำงานของเรา
- `recall` = ดึง context งานเก่าจากแหล่งที่เข้าถึงได้
- `ketchup` = สรุปสิ่งที่เปลี่ยนใน chat ปัจจุบันและสิ่งที่รอตัดสินใจ
- `ketchup-video` = สรุป progress เป็นวิดีโอสไลด์สั้นแบบไม่มีเสียง
- `unslop` = ปรับข้อความให้กระชับ ลดภาษา AI
- `bro` = อธิบายเรื่องยากให้เข้าใจง่าย
- `technical-writing` = เขียน README / docs / RFC / PR
- `no-prose` = ตรวจข้อความที่ agent ต้องอ่าน เช่น `AGENTS.md`; ย้ายกฎที่บังคับได้ไปไว้ใน types, lint หรือ tests แล้วทดลองตัดข้อความที่เหลือเพื่อดูว่ายังจำเป็นไหม
- `make-bot-ui` = สร้าง UI สั่ง Grok Bot ผ่าน webhook

---

## 2. PRINCIPLE SKILLS (24 ตัว)

หลักการที่ pstack ใช้ควบคุมวิธีคิดและคุณภาพโค้ด

หมายเหตุ: ชื่อ skill จริงมี prefix `principle-` เช่น `principle-fix-root-causes`

### [Core]

- `laziness-protocol` = แก้ให้น้อยและเรียบง่ายที่สุด
- `foundational-thinking` = ออกแบบโครงสร้างพื้นฐานให้ถูกก่อน coding
- `redesign-from-first-principles` = ออกแบบใหม่จาก requirement จริง
- `attack-the-premise` = แก้ไม่หายให้ย้อนตรวจ assumption
- `subtract-before-you-add` = ลบของซ้ำ/ไม่จำเป็น ก่อนเพิ่มโค้ด
- `minimize-reader-load` = ทำโค้ดให้อ่านง่าย ลด abstraction
- `outcome-oriented-execution` = มุ่งไป target architecture
- `experience-first` = ให้ความสำคัญกับ UX จริง
- `exhaust-the-design-space` = ทดลองหลาย design ก่อนเลือก
- `build-the-lever` = สร้าง tool/script ลดงานซ้ำ

### [Architecture]

- `model-the-domain` = เลือกโครงสร้างที่สื่อกฎของโดเมน เช่น state machine, typed model หรือตาราง แทนเงื่อนไขกระจายหลายไฟล์
- `boundary-discipline` = จัด validation / errors ที่ boundary
- `type-system-discipline` = ใช้ types ป้องกัน invalid state
- `make-operations-idempotent` = retry แล้วไม่เกิด side effects ซ้ำ
- `migrate-callers-then-delete-legacy-apis` = ย้าย callers แล้วลบ API เก่า
- `separate-before-serializing-shared-state` = แยก shared state ก่อนใช้ lock

### [Verification]

- `prove-it-works` = ทดสอบจริงก่อนบอกว่า Done
- `fix-root-causes` = แก้ต้นเหตุ ไม่ patch อาการ
- `sequence-verifiable-units` = แบ่งงานเป็นส่วนเล็กที่ verify ได้
- `test-behavior-not-implementation` = test behavior ไม่ผูก internal code
- `explain-the-number` = ตรวจที่มาและความหมายของ metric

### [Agent / Context]

- `guard-the-context-window` = แยกงานค้นข้อมูลปริมาณมากให้ subagents เมื่อเหมาะสม แล้วเก็บเฉพาะสรุปในแชตหลัก
- `never-block-on-the-human` = เดินหน้างานที่ย้อนกลับได้ในขอบเขตที่อนุญาต ไม่ข้าม approval ของงานเสี่ยง

### [Meta]

- `encode-lessons-in-structure` = เปลี่ยนคำเตือนที่ต้องพูดซ้ำให้เป็นกฎที่ตรวจได้ เช่น lint, tests หรือ runtime checks

---

## 3. POTETO-MODE PLAYBOOKS (22 ตัว)

Playbook = workflow ภายใน poteto-mode ไม่ใช่ skill แยก

### [Coding]

- `investigation` = สำรวจและตอบคำถามแบบ read-only
- `bug fix` = reproduce → root cause → fix → test
- `perf` = ตรวจและแก้ performance bottleneck
- `hillclimb` = optimize วนรอบ วัดผลทุกครั้ง
- `runtime forensics` = debug ปัญหา runtime จริง
- `trace forensics` = วิเคราะห์ traces / profiles
- `feature` = ออกแบบ + implement feature ใหม่
- `refactoring` = ปรับ structure โดยไม่เปลี่ยน behavior
- `prototype` = ทดลองแนวทางก่อนทำจริง
- `visual parity` = ทำ UI ให้ตรง design/reference

### [Skills / Evaluation]

- `authoring a skill` = สร้างหรือแก้ `SKILL.md`
- `eval` = เทียบ skill / prompt กับ baseline บนโจทย์เดียวกัน ตรวจด้วยเกณฑ์อัตโนมัติก่อน และใช้ผู้ประเมินแบบไม่รู้ว่า output มาจาก variant ไหนเมื่อจำเป็น

### [PR / Delivery]

- `babysit` = ติดตาม PR / CI / review comments ให้ merge-ready
- `shipping` = verify และ merge PR/stack เมื่อได้รับมอบหมาย
- `autonomous run` = ทำงานยาวตามขอบเขตที่อนุญาต
- `autopilot-full` = ดูแลหลาย PR แบบหลาย agents จน merge
- `autopilot-stack` = verify PR แต่ละตัวแล้วส่งให้ผู้ใช้ review โดยไม่ merge; stack เฉพาะ PR ที่พึ่งกัน
- `session pickup` = ทำงานต่อจาก session เก่า
- `pause safely` = หยุดงานพร้อมเก็บ state
- `multi-phase plan` = วางแผนหลาย phases
- `worktree cleanup` = cleanup worktrees
- `opening a pr` = เตรียม commits และสร้าง PR

---

## 4. สูตรเลือก Skills ตามงาน (USE CASES)

### [Task / Requirement / Planning]

**รับ Task ใหม่จาก BA / SA / Manager**  
`poteto-mode (investigation / read-only)`  
→ รีวิว requirement, scope, acceptance criteria, risks และ implementation plan

**ตรวจ Requirement ว่าครบหรือไม่**  
`sharpen + in-your-own-words`  
→ วิเคราะห์ requirement, missing details, edge cases

**รู้ปัญหาคร่าว ๆ แต่ยังไม่รู้ควรเรียกว่าอะไร**  
`reframe`  
→ หาศัพท์ที่ตรงปัญหาเพื่อค้นข้อมูลหรือเขียนโจทย์ใหม่; ถ้ารู้โจทย์แล้วแต่ prompt ยังไม่คม ใช้ `sharpen`

**วางแผน Implement Task**  
`poteto-mode + architect`  
→ วิเคราะห์ระบบเดิมและวาง implementation approach

**ตรวจว่าวิธีที่ออกแบบดีที่สุดหรือยัง**  
`architect (review-only)`  
→ เปรียบเทียบ alternatives, complexity, correctness และ maintainability

**ตรวจการใช้ true/false, enum, nullable**  
`architect + type-system-discipline`  
→ ตรวจ boolean semantics, invalid states และทางเลือกที่เหมาะสม

**วิเคราะห์ Impact ก่อนเริ่มงาน**  
`blast-radius`  
→ ตรวจ affected modules, callers และ dependencies

### [Review / Summary / Progress]

**สรุปสิ่งที่ทำใน Chat ปัจจุบัน**  
`ketchup`  
→ สรุป progress และสิ่งที่เปลี่ยนไปใน chat

**สรุปงานเป็นวิดีโอ**  
`ketchup-video`  
→ แสดง progress เป็นวิดีโอสไลด์สั้น

**สรุปและรีวิวงานที่ทำมาใน Repo**  
`poteto-mode (investigation / read-only)`  
→ ตรวจ git diff, commits, changes, tests และ pending work

**ตรวจคุณภาพ Code ที่ทำเสร็จ**  
`interrogate`  
→ หา bugs, code smells, regressions และ correctness issues

**ตรวจว่างานตรงตาม Task หรือไม่**  
`poteto-mode (investigation / read-only)`  
→ เทียบ requirement, acceptance criteria และ implementation จริง

**ตรวจ Code ว่ามีปัญหาซ่อนอยู่ไหม**  
`interrogate + blast-radius`  
→ ตรวจ logic, edge cases และ regression risks

**สรุปบทเรียนหลังจบงาน**  
`reflect`  
→ วิเคราะห์สิ่งที่ดี/ผิดพลาด และปรับปรุง workflow

**กลับมาทำงานเก่าต่อ**  
`recall` หรือ `poteto-mode (session pickup)`  
→ กู้ context และสถานะงานเดิม

### [Bug Fix / Debugging]

**แก้ Bug ทั่วไป**  
`poteto-mode + tdd`  
→ reproduce → root cause → fix → regression test

**แก้ Race Condition / Duplicate Save**  
`how + tdd + blast-radius + interrogate`  
→ วิเคราะห์ concurrency, shared state, retry และ idempotency

**แก้ API Error / Exception**  
`poteto-mode (bug fix)`  
→ trace request, logs, root cause และแก้ไข

**แก้ Bug ที่แก้หลายรอบแล้วยังไม่หาย**  
`attack-the-premise + poteto-mode`  
→ ตรวจ assumption ใหม่ ไม่ patch ซ้ำ

**แก้ Data ไม่ตรง / Save ไม่ครบ**  
`how + tdd`  
→ trace FE → API → Service → DB

**ตรวจ Memory Leak / CPU สูง**  
`poteto-mode (runtime forensics)`  
→ ตรวจ runtime metrics และ profiling

**วิเคราะห์ Logs / Traces / Heap Profile**  
`poteto-mode (trace forensics)`  
→ ตรวจ profiling artifacts และ bottleneck

### [Feature / Implementation]

**เพิ่ม Feature ใหม่**  
`poteto-mode + architect`  
→ requirement → design → implement → verify

**เพิ่ม Business Logic**  
`architect + model-the-domain`  
→ ออกแบบ domain model และ state

**เพิ่ม API Endpoint**  
`poteto-mode (feature)`  
→ ออกแบบ API contract, validation และ tests

**เพิ่ม Feature หลาย Layer (FE + BE + DB)**  
`poteto-mode`  
→ ตรวจ end-to-end flow และ dependencies

**ออกแบบ Architecture ใหม่**  
`architect + arena`  
→ เปรียบเทียบ design หลายแนวทาง

**ทดลอง Library / Technology ใหม่**  
`poteto-mode (prototype)`  
→ ทำ POC และตรวจผลจริง

**ออกแบบ Complex State / Workflow**  
`architect + statechart`  
→ วิเคราะห์ state transitions, edge cases และ behavior

### [Refactor / Architecture]

**Refactor Code**  
`architect + blast-radius`  
→ ปรับ structure และตรวจว่า behavior เดิมยังถูกต้อง

**Clean Code / ลด Complexity**  
`laziness-protocol + subtract-before-you-add`  
→ ลด duplicated code และ abstraction ที่ไม่จำเป็น

**Refactor Shared Helper / Library**  
`architect + blast-radius + interrogate`  
→ ตรวจ callers, dependencies และ regression risks

**API Migration / เปลี่ยน Endpoint**  
`how + blast-radius`  
→ ตรวจ API contracts และ callers

**เปลี่ยน Database Schema**  
`blast-radius + architect`  
→ ตรวจ queries, entities, mapping และ migrations

**ปรับ Concurrency / Shared State**  
`architect + separate-before-serializing-shared-state`  
→ วิเคราะห์ state ownership และ synchronization

**ออกแบบ Retry / Idempotency**  
`architect + make-operations-idempotent`  
→ ป้องกัน duplicate side effects

### [Testing / QA / Verification]

**เขียน Unit Test / Regression Test**  
`tdd`  
→ failing test → fix → refactor

**สร้าง E2E Test Workflow**  
`create-verification-skill`  
→ สร้าง reusable test workflow สำหรับ UI/API

**อัปเดต E2E Workflow เดิม**  
`maintain-verification-skill`  
→ ปรับ tests ให้ตรงกับระบบปัจจุบัน

**ตรวจ Functionality หลัง Implement**  
`poteto-mode (investigation)`  
→ ตรวจ expected behavior และหลักฐานที่มีโดยไม่แก้โค้ด; ถ้าต้องรัน checks ใหม่ ให้ระบุไว้ในโจทย์

**ตรวจ Concurrent Operations / Invariants**  
`create-formal-verification-skill`  
→ พิสูจน์ safety properties เมื่อ formal methods เหมาะสม

**ตรวจ State Machine**  
`statechart`  
→ แสดง state transitions และเปรียบเทียบกับ spec

**ตรวจ TypeScript Type Safety**  
`typescript-best-practices`  
→ ตรวจ types, null handling และ invalid states

**ตรวจ UI เทียบ Design**  
`poteto-mode (visual parity)`  
→ เปรียบเทียบ visual output กับ reference

### [Performance / Optimization]

**Optimize API Performance**  
`poteto-mode (perf) + benchmark-checklist`  
→ baseline → profiling → optimize → benchmark

**ตรวจว่า Refactor เร็วขึ้นจริงหรือไม่**  
`benchmark-checklist`  
→ ตรวจ latency, throughput และ measurement validity

**Optimize Query / Database**  
`poteto-mode (perf)`  
→ วิเคราะห์ slow query, query plan และ bottleneck

**Optimize หลายรอบ**  
`poteto-mode (hillclimb)`  
→ ทดลอง optimization และวัดผลทุก iteration

### [Code Review / Git / Delivery]

**Review Git Diff**  
`interrogate`  
→ ตรวจ correctness, potential bugs และ regressions

**Review PR ก่อน Merge**  
`interrogate + blast-radius`  
→ ตรวจ code quality และผลกระทบข้าม modules

**ตรวจความพร้อมก่อน Deploy**  
`poteto-mode (investigation / read-only)`  
→ ตรวจ tests, CI, config และ deployment risks โดยไม่ deploy

**Verify และ Merge PR/Stack**  
`poteto-mode (shipping)`  
→ ตรวจความพร้อมแล้ว merge ตามขอบเขตที่อนุญาต

**ติดตาม PR / CI**  
`poteto-mode (babysit)`  
→ ตรวจ CI failures, review comments และ conflicts

**เปิด Pull Request**  
`poteto-mode (opening a pr)`  
→ จัด commits และสร้าง PR

**Cleanup Git Worktrees**  
`poteto-mode (worktree cleanup)`  
→ ตรวจสถานะก่อน cleanup

### [Code Understanding]

**วิเคราะห์ Code Flow**  
`how`  
→ ไล่ function calls, routes และ dependencies

**ทำความเข้าใจ Codebase**  
`teach`  
→ อธิบาย architecture, flow และ design decisions

**รู้ว่าโค้ดเดิมเขียนแบบนี้ทำไม**  
`why`  
→ ตรวจ git history, docs และ design rationale

**ตรวจ Dependencies ข้าม Modules**  
`how + blast-radius`  
→ หา callers และ impact

### [Multi-Agent / Large Tasks]

**ให้หลาย Agents เสนอ Solution**  
`arena`  
→ เปรียบเทียบ implementation หรือ architecture

**แบ่งงานหลาย Modules ทำ Parallel**  
`swarm`  
→ กระจายงานให้ agents แล้วรวม results

**งานใหญ่หลาย Phases**  
`poteto-mode (multi-phase plan)`  
→ แบ่งหน่วยงานตาม dependency และกำหนดวิธี verify ของแต่ละส่วน; ใช้ `swarm` เมื่อมีส่วนที่ทำขนานได้จริง

**งานหลาย PRs**  
`poteto-mode (multi-phase plan)`  
→ วางแผนแบ่งงานและลำดับ dependency

**ทำงานต่อเนื่องตามขอบเขตที่อนุญาต**  
`poteto-mode (autonomous run)`  
→ ดำเนินงานหลายขั้นตอนโดยไม่ถามทุกขั้น

### [AI Workflow / Documentation]

**AI ทำผิดซ้ำ**  
`correct`  
→ วิเคราะห์ mistakes แล้วสร้าง rules, tests หรือ lint ป้องกัน

**สร้าง Custom Agent Workflow**  
`automate-me`  
→ สร้าง reusable skill จากวิธีทำงานประจำ

**สร้าง Skill ใหม่**  
`poteto-mode (authoring a skill)`  
→ ออกแบบ `SKILL.md` และทดสอบ workflow

**ประเมิน Skill / Prompt**  
`poteto-mode (eval)`  
→ กำหนดโจทย์และเกณฑ์ผ่านล่วงหน้า เทียบ baseline กับ variant และทดลองตัดคำสั่งทีละส่วนเมื่ออยากรู้ว่าส่วนไหนสร้างผล

**ลดคำสั่งซ้ำใน AGENTS.md / rules / skills**  
`no-prose`  
→ จำกัดขอบเขตให้ชัด แยกกฎที่บังคับได้ออกไปไว้ในโค้ดหรือ checks; อย่าลบ guardrail จนกว่าตัวบังคับแทนจะตรวจผ่าน

**เขียน README / Technical Docs**  
`technical-writing`  
→ สร้าง documentation ที่กระชับและเป็นระบบ

**ปรับข้อความให้อ่านง่าย**  
`unslop`  
→ ลดภาษา AI และข้อความที่ไม่จำเป็น

**อธิบาย Technical ให้เข้าใจง่าย**  
`bro`  
→ แปลงคำอธิบายซับซ้อนให้เข้าใจง่าย

---

## 5. PROMPT TEMPLATES (Codex CLI / Orca)

### [Review Task ก่อนเริ่ม Develop]

```
$poteto-mode

Review this task before implementation.
Use read-only investigation.

- Summarize requirements and expected behavior.
- Identify missing details and edge cases.
- Analyze existing code flow and dependencies.
- Evaluate implementation options and risks.
- Recommend the simplest robust approach.
- Provide implementation plan and verification checklist.

Do not modify code, commit, or push.
```

### [Review งานที่ทำเสร็จแล้ว]

```
$poteto-mode

Review and summarize the work completed so far.
Use read-only investigation.

- Inspect git status, commits, and diff.
- Summarize implemented changes.
- Compare implementation against requirements.
- Identify bugs, risks, and regressions.
- Report test results and missing verification.
- List completed, incomplete, and pending work.
- Recommend improvements and next steps.

Base findings on actual code and evidence.
Do not modify code, commit, or push.
```

### [Review Design / Best Practice]

```
$poteto-mode

Review the current implementation.

- Is this the best approach for this use case?
- Compare reasonable alternatives.
- Check correctness, edge cases, and complexity.
- Evaluate readability and maintainability.
- Recommend whether to keep or improve the design.
- Avoid overengineering.

Review only. Do not modify code.
```

### [Fix Bug]

```
$poteto-mode

Investigate and fix the reported bug.

- Reproduce the issue first.
- Identify the root cause.
- Add a regression test where practical.
- Implement the minimal correct fix.
- Check related flows for regressions.
- Run tests and verify actual behavior.
```

### [Code Review]

```
$interrogate

Review the current git diff.

Focus on:
- Correctness and logic errors
- Race conditions and edge cases
- Regressions and API contracts
- Code quality and maintainability

Report actionable findings with file references.
Review only. Do not modify code.
```

### [Analyze Code Flow]

```
$how

Analyze the current implementation and call flow.

Prefer CodeGraph MCP for architecture discovery.
Verify findings against current source code.
Explain dependencies and important behavior.
Do not modify code or reindex CodeGraph.
```

### [Impact Analysis]

```
$blast-radius

Analyze the impact of current changes.

Check affected callers, APIs, database mappings,
shared state, and potential regressions.

Provide evidence for critical assumptions.
Review only. Do not modify code.
```

### [Performance]

```
$poteto-mode

Investigate the performance bottleneck.

- Establish a measurable baseline.
- Identify the actual bottleneck.
- Evaluate optimization options.
- Implement the smallest effective improvement.
- Benchmark before and after.
- Report verified results.
```

---

## 6. QUICK DECISION — สูตรจำเร็ว

### [งานทั่วไป]

- ไม่รู้ใช้ Skill ไหน → `$poteto-help`
- งานใหญ่ / หลายขั้นตอน → `$poteto-mode`
- รับ Task ใหม่ → `$poteto-mode` (read-only)
- Review Requirement → `$sharpen`
- ยังไม่รู้ศัพท์เฉพาะของปัญหา → `$reframe`
- เช็คว่า AI เข้าใจ Task ไหม → `$in-your-own-words`
- ตรวจ Design ว่าดีที่สุดไหม → `$architect`
- ตรวจ Boolean / Enum / State → `$architect`

### [Review / Summary]

- สรุปสิ่งที่ทำใน Chat → `$ketchup`
- สรุป Chat เป็นวิดีโอ → `$ketchup-video`
- สรุปงานที่ทำมาใน Repo → `$poteto-mode` (read-only)
- ตรวจงานเทียบ Requirement → `$poteto-mode` (read-only)
- ตรวจ Code ที่เขียนแล้ว → `$interrogate`
- เช็คผลกระทบของโค้ด → `$blast-radius`
- สรุปบทเรียน → `$reflect`

### [Coding]

- แก้ Bug → `$poteto-mode`
- เพิ่ม Feature → `$poteto-mode`
- Refactor → `$poteto-mode`
- ดู Code Flow → `$how`
- ดูเหตุผล Design เดิม → `$why`
- เรียนรู้ Codebase → `$teach`
- ออกแบบ Architecture → `$architect`
- ทำ Regression Test → `$tdd`

### [Testing / Performance]

- สร้าง E2E Workflow → `$create-verification-skill`
- ตรวจ State Machine → `$statechart`
- ตรวจ Performance → `$benchmark-checklist`
- Optimize Performance → `$poteto-mode`
- ตรวจ UI เทียบ Reference → `$poteto-mode` (visual parity)

### [Multi-Agent / Automation]

- เทียบหลาย Solutions → `$arena`
- แบ่งงานหลาย Agents → `$swarm`
- งานใหญ่หลาย Phases → `$poteto-mode`
- AI ทำผิดซ้ำ → `$correct`
- สร้าง Workflow ส่วนตัว → `$automate-me`
- ลดคำสั่งซ้ำที่ agent ต้องอ่าน → `$no-prose`
- ทำงานเก่าต่อ → `$recall`

---

## 7. CODEX CLI / ORCA NOTES

**ติดตั้งจาก repo นี้:** ใช้ `skills/` ที่ root (ชุด portable) ไม่ใช่ `pstack/skills/` (สำเนา official) ดู [วิธีลงสำหรับ Codex, OMP, Claude Code และ Antigravity](harness/install.md)

**เครื่องที่ใช้ชุด `backnotprop/pstack` เดิม:** สำรองก่อนเปลี่ยนมาใช้ชุด portable จาก repo นี้ และอย่าคัดลอกทับแบบผสมทั้งสองชุด `update-pstack` ที่ตั้งให้ตาม `backnotprop/pstack` ยังไม่อัปเดตจาก repo นี้

ตั้งค่า model และ reasoning:

```
$setup-pstack
```

ตำแหน่ง config สำหรับ Codex:

```
~/.agents/pstack-models.md
```

**Recommended Settings**

- Budget ใน `$setup-pstack` → `medium` เป็นชื่อ preset ไม่ใช่ effort `medium`; role ที่ตั้งต้นเป็น `xhigh` จะลดเป็น `high`
- Model Roles → `inherit-parent` หรือ `auto` เมื่อต้องการใช้ model ตาม Codex session; เลือก model แยกเฉพาะ role ที่เครื่องมือรองรับและมีเหตุผลให้ใช้ต่างกัน
- Multi-Agent → ใช้เฉพาะงานที่ต้องการ parallel หรือหลายมุมมอง
- Review งาน → สั่ง `read-only` ให้ชัดเจน
- Architecture Discovery → ใช้ CodeGraph MCP เมื่อเหมาะสม
- Exact Symbol Search → ใช้ `rg` / ตรวจ source จริง
- Verification → รัน tests และตรวจ runtime จริง

**Important**

- `poteto-mode` เลือก workflow และ skills ตามที่จำเป็น ไม่ได้เรียกทุก skill เสมอ
- ถ้าเรียก skill เดี่ยว ต้องติดตั้ง dependencies ที่ skill นั้นต้องใช้ด้วย
- Skills บางตัวต้องใช้ subagents, MCP หรือ browser tooling; อย่าสมมติว่าเครื่องมือเฉพาะ Cursor เช่น `cursor-team-kit` มีใน Codex ให้ใช้ทางเลือกในหัวข้อ Harness ของ `poteto-mode` หรือระบุสิ่งที่ตรวจไม่ได้
- `poteto-mode` ไม่ควรใช้ทุกงาน เพราะเพิ่มเวลาและ token ได้
- `Review only` เพื่อป้องกันการแก้โค้ดที่ไม่ได้ร้องขอ
- การ deploy, ลบข้อมูล หรือเปลี่ยน shared resources ต้องเคารพ approval gates
- `Done` ต้องมีหลักฐานว่า verify แล้ว

---

## 8. RECOMMENDED WORKFLOW

**Task Review**  
`Requirement → Investigation → Impact → Approach → Plan`

**Feature Development**  
`Requirement → How → Architect → Implement → Test → Review → Verify`

**Bug Fix**  
`Reproduce → Root Cause → TDD → Fix → Regression Test → Verify`

**Refactor**  
`How → Architect → Blast Radius → Refactor → Tests → Interrogate`

**Code Review**  
`Git Diff → Interrogate → Blast Radius → Findings → Verification`

**Performance**  
`Baseline → Profile → Optimize → Benchmark → Verify`

**Review Completed Work**  
`Git Status → Diff/Commits → Summary → Code Review → Tests → Pending`

**Large Task**  
`multi-phase plan → แยก dependency → swarm เฉพาะส่วนที่เป็นอิสระ → รวมผลและ verify`

---

## 9. FINAL RULE

**งานเล็ก** → Codex ปกติ / Skill เฉพาะทาง

**งานใหญ่** → `$poteto-mode`

**อยากสรุปงาน** → `$ketchup` หรือ `$poteto-mode` ถ้าต้องตรวจ Repo

**อยากรีวิวโค้ด** → `$interrogate`

**อยากตรวจ Architecture** → `$architect`

**อยากตรวจผลกระทบ** → `$blast-radius`

**อยากให้ AI ทำตั้งแต่ต้นจนจบ** → `$poteto-mode` พร้อมระบุจุดจบและขอบเขต เช่น «แก้และ verify แต่ไม่ commit/push»

**อยากแค่วิเคราะห์ ไม่แก้โค้ด** → `Review only. Do not modify code.`

**ก่อนบอก Done** → `Prove it works.`

หลักการจำ:  
**Understand → Design → Implement → Review → Verify**