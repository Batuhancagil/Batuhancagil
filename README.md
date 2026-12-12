# Hi, I'm Batuhan 👋

When you tap your card for a beer at a festival, get your QR scanned at a concert gate, or scan the QR on your table to order and pay right away, part of the system behind it went through my hands. I work **full-stack** at **[EventPayPro](https://github.com/EventPayPro)**, across the admin panel, the API and the mobile web app.

> Code isn't really tested on localhost. It's tested in a festival queue of 5,000 people. 🎪

---

## 🎢 The life of a task

Every task takes the same route. No shortcuts, not even for "urgent" ones.

```mermaid
flowchart TB
    subgraph S1["① Understand & build"]
        direction LR
        A["🎫 Task lands<br/>in Jira"] --> B["🔍 Data first<br/>logs, reports, real orders"] --> C["🌿 Feature<br/>branch"] --> D["🧪 Try it locally<br/>against a mock API"]
    end
    subgraph S2["② Ship through the environments"]
        direction LR
        E["📬 PR →<br/>development"] --> F["🧑‍🔬 Verify on the<br/>test environment"] --> G["📬 PR →<br/>beta"] --> H["📬 PR →<br/>master"]
    end
    subgraph S3["③ Go live"]
        direction LR
        I["🏟️ Live test<br/>at the venue"] --> J["🧹 Close +<br/>branch cleanup"]
    end
    S1 --> S2 --> S3
```

---

## 📜 House rules

| # | Rule | Why |
|---|---|---|
| 1 | **No direct pushes to environment branches.** Branch → PR → merge, no exceptions. | Every story that starts with "it's just one line" ends badly. |
| 2 | **Evidence before code.** No guessing: a log line, a report row, a real order. | Half of all bugs confess once you ask the right question. |
| 3 | **Before / after.** Every UI change is shown side by side, with the same content. | "I think it looks better" is not evidence. |
| 4 | **Build what's needed today.** If it's needed tomorrow, build it tomorrow. | Nobody wants to maintain an abstraction nobody asked for. |
| 5 | **Be gentle with external APIs.** No polling every second; cache, then fetch only what changed. | POS systems get tired too. 🫠 |
| 6 | **A status update has two headings:** *Open (on us)* and *In progress (on others)*. | Nobody reads a long status report. |
| 7 | **Clean up when a task closes.** Worktrees, branches, notes, after checking no commit gets lost. | Clean desk, clear head. |

---

## ⏱️ A weekday (roughly)

```yaml
09:00  ☕  Scan Jira, write the "Open (on us)" list
09:30  🔍  Check yesterday's field issue against real data
11:00  🌿  Branch, code, try it against a mock API
14:00  📬  PR × 3  (development → beta → master)
16:00  📟  Message from the venue: "terminal not found" → dive into the logs
17:30  🧾  Invoices, reports, reconciliation: down to the last cent
18:30  🧹  Clean up closed tasks, write tomorrow's list
```

---

## 📊 Scoreboard: the last 4 months *(Aug → Dec 2026)*

```
Pull requests  ██████████████████████████████  585
  Admin panel  ███████████████                 302
  Mobile web   █████████                       178
  API          █████                           105
Tasks          ██████                          116
Busiest month  November: 202 PRs in one month 🔥
```

**Where the time went:** ticketing · wallets & payments · POS and hotel system integrations · e-invoicing · revenue and ticket reports · scan-to-order & pay

---

## 🧰 Toolbox

**Work:** React · Redux · Tailwind · PHP / Laravel · PostgreSQL · REST integrations (POS, PMS, payments, e-invoicing)<br/>
**After hours:** TypeScript · Next.js · Python · Railway<br/>
**Sidekick:** [Claude Code](https://claude.com/claude-code). It learned my house rules too: it doesn't push to environment branches either. 🤖

---

## 🛠️ After hours

| Project | What it does |
|---|---|
| [private-tutoring-v2](https://github.com/Batuhancagil/private-tutoring-v2) | A dashboard for private tutors: students, lessons and curriculum |
| [suadiye-kurek-bot](https://github.com/Batuhancagil/suadiye-kurek-bot) | An auto-booking bot that grabs rowing class spots 🚣 (writing a bot beats setting an alarm) |
| [pathfinder-manager-v2](https://github.com/Batuhancagil/pathfinder-manager-v2) | Pathfinder 2e character and session manager 🎲 |
| [btk-tennis-league](https://github.com/Batuhancagil/btk-tennis-league) | League management for a tennis club 🎾 |

---

<sub>This page took the same route: draft, approval, then ship. ✅</sub>
