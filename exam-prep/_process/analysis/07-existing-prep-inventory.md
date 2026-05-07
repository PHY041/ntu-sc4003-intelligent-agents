# 07 — Existing Prep Inventory (SC4003)

**Generated:** 2026-04-29 (T-17h to exam) | **Exam:** 2026-04-30 17:00

**Sources audited:**
- `papers/SC4003_Revision_Kit.txt` (2365 lines, comprehensive notes converted from .docx)
- `~/Downloads/SC4003_Exam_Plan/` (12 .md files, ~3000 lines total)
- `~/Downloads/SC4003_iPad/` (PDF mirror of the plan + lecture slides)
- `~/Downloads/SC4003_Exam_Study_Guide.docx` → `/tmp/study_guide.txt` (623 lines, near-duplicate of revision kit)

---

## Section 1 — What's already covered in the revision kit

Symbols: ✓ exam-quality memorized | ⚠ notes exist but sketchy/incomplete | ✗ missing

### Tier S (must-know, ~40% of paper)

| Module | Topic | Status | Where |
|---|---|---|---|
| M3 | MDP formalism ⟨S,A,P,R,γ⟩ + Bellman | ✓ | Cheatsheet §1, Revision Kit (extensive), Drills Ex1-4 |
| M3 | Value Iteration pseudocode + worked example | ✓ | Drills Ex1 (3×3 grid full trace), Mock Q1c (2-iter trace) |
| M3 | Policy Iteration (eval + improve) | ✓ | Drills Ex2, Mock Q1d, Revision Kit detailed |
| M3 | Q-learning update + ε-greedy + SARSA distinction | ✓ | Cheatsheet, Drills Ex4, flashcards |
| M3 | VI vs PI tradeoff | ✓ | Mock solutions Q1d explicit |
| M8.1 | Dominant strategy / Nash eq (pure) | ✓ | Cheatsheet §2, Drills Ex7-9, Mock Q2a |
| M8.1 | Mixed NE | ⚠ | One worked example (Drills Ex8 matching pennies). Could use 1 more rep |
| M8.1 | Pareto optimality + Social welfare | ✓ | Cheatsheet, Drills Ex10 |
| M8.1 | Prisoner's Dilemma matrix + paradox | ✓ | Cheatsheet (with PD matrix conflict warning), Revision Kit |
| M8.1 | IPD + backwards induction | ✓ | Mock Q2b full proof, Revision Kit |
| M8.1 | Axelrod 4 principles + TFT 4 properties | ✓ | Cheatsheet, Mock Q2c, flashcards |
| M8.2 | English/Dutch/FPSB/Vickrey comparison table | ✓ | Cheatsheet §6 |
| M8.2 | Vickrey truth-telling 2-case proof | ✓ | Cheatsheet §4, Mock Q3a (full proof), Revision Kit |
| M8.2 | Revenue Equivalence Theorem | ✓ | Cheatsheet, Revision Kit |
| M8.2 | Winner's curse private vs common value | ✓ | Cheatsheet, Revision Kit |
| M8.2 | VCG + combinatorial auctions + WDP NP-hardness | ⚠ | One-liner only; no worked combinatorial example |
| M8.4 | Coalition (N,v), characteristic function | ✓ | Cheatsheet §3 |
| M8.4 | Shapley formula + permutation method | ✓ | Drills Ex11 (full 3-agent calc), Mock Q3b (6 permutations explicit) |
| M8.4 | 4 Shapley axioms (Eff/Sym/Add/Dummy) | ✓ | Cheatsheet, flashcards |
| M8.4 | Core conditions + worked check | ✓ | Drills Ex12, Mock Q3c |
| M8.4 | Superadditivity | ✓ | Mock Q3b(i), Cheatsheet |
| M8.4 | Induced graph Shapley (φ=½Σwᵢⱼ) | ⚠ | Formula in cheatsheet but no worked example |

### Tier A (high-value, ~35%)

| Module | Topic | Status | Where |
|---|---|---|---|
| M7 | CNP 5 phases + Manager/Contractor roles | ✓ | Cheatsheet §5, Drills Ex15 (message trace), Mock Q4a |
| M7 | CDPS 3 phases | ✓ | Cheatsheet §9, Revision Kit |
| M7 | Task vs Result sharing comparison | ✓ | Cheatsheet §9 |
| M7 | Marginal cost formula | ✓ | Cheatsheet |
| M6 | Speech acts (Loc/Illoc/Perloc) + door example | ✓ | Cheatsheet §10, Mock Q4b |
| M6 | FIPA ACL performatives | ✓ | Cheatsheet §7 |
| M6 | Shared ontology necessity | ✓ | Mock Q4b(ii) |
| M3 ext | BDI + 3 commitment strategies | ✓ | Cheatsheet §4 (Side 2), Revision Kit |
| M3 ext | BDI control loop (brf/options/filter/plan) | ✓ | Cheatsheet, Revision Kit |
| M8.3 | Plurality / Borda / Sequential majority | ⚠ | Cheatsheet table + Mock Q4c (full Borda+IIA worked example). Real PDF only added 2026-04-21 |
| M8.3 | Condorcet paradox | ⚠ | Mentioned in cheatsheet, no fully worked cycle example |
| M8.3 | Pareto property + IIA + Arrow's theorem | ✓ | Mock Q4c part (iii), cheatsheet, quiz Q80 |
| M9 | LLM vs AI Agent | ⚠ | Mock Q4d gives only 2 differences + 4 components one-liner. No deep coverage |
| M9 | RL for AI agents | ⚠ | Just mentioned, no worked link to Q-learning |
| M9 | Agent components (perception/memory/planning/action) | ✓ | Mock Q4d(ii) |

### Tier B/C (foundations + skim)

| Module | Topic | Status | Where |
|---|---|---|---|
| M2 | PEAS framework | ✓ | Cheatsheet §3 (Side 2), Revision Kit |
| M2 | 5 environment properties | ✓ | Cheatsheet §1 (Side 2), Mock Q1a(ii) |
| M2 | Agent hierarchy (5 types) | ✓ | Cheatsheet §2 (Side 2) |
| M2 | Rationality ≠ omniscience | ✓ | Mock Q1a(i) |
| M0/M1 | Agent definitions | ✓ | Revision Kit |
| M0/M1 | MEU principle + EU calculation | ✓ | Cheatsheet §5, Mock Q1b, Drills Ex5 |
| M0/M1 | Decision networks | ⚠ | Definition only, no worked example. T3.2 referenced but not solved in kit |
| M0/M1 | Risk + exponential utility solve-for-R | ⚠ | Drills Ex6 has it BUT the example is degenerate (R→∞). T2.2b style problem not properly drilled |
| M0/M1 | Allais/framing/ambiguity aversion | ✗ | Listed as terms only |
| M4 | Subsumption / PRS / IRMA | N/A | Lecturer confirmed NOT TESTED |

---

## Section 2 — Quality assessment

**Overall: HIGH quality.** This is a well-structured, multi-format kit. It is far above what most students bring 17h before an exam.

**Strengths:**
- **Layered redundancy:** Same content in compressed (cheatsheet) + expanded (revision kit) + drilled (computation drills) + tested (mock + quiz bank) form. Good for spaced retrieval.
- **Cheatsheet (04) is exam-grade.** Two-sided A4, all critical formulas + lookup tables + Vickrey 2-line proof. If allowed in the exam, this alone is worth ~30 marks.
- **Mock paper + worked solutions (05/06) is the best asset.** 25 marks each across 4 questions, lecturer-style marking hints (`[✓ marking hint]`, `[!! common mistake]`). Mirrors expected NTU SCSE format.
- **Computation drills (09)** with hidden solutions force active recall — Ex1, Ex2, Ex11, Ex12 are all on the critical path.
- **Lecturer signal embedded:** PD matrix conflict warning (the kit uses lecturer's `(2,2)/(4,1)/(1,4)/(3,3)` not Wooldridge's). Vickrey proof rehearsed in 3 places.
- **iPad PDF mirror** — student can study without laptop access.

**Weaknesses:**
- **Verbose in places.** `SC4003_Revision_Kit.txt` is 2365 lines and the study_guide.docx is a near-duplicate. Reading both at T-17h is impossible. Consolidate to cheatsheet + mock solutions only.
- **Module 8.3 (Voting) is THIN.** Cheatsheet has a 4-row placeholder table; only 1 worked Borda example (Mock Q4c). No Condorcet cycle worked, no sequential-majority example. PDF was downloaded late (2026-04-21).
- **Module 9 (AI Agent) is THIN.** ~5 marks of content. Mock Q4d covers the bare minimum. RL-for-agent connection to Q-learning is missing.
- **Decision networks (T3.2-style).** Defined but no full worked example for value-of-information.
- **Exponential utility solve-for-R** — the only drill (Ex6) is degenerate. Need a non-degenerate T2.2b-style problem.
- **Combinatorial auctions / VCG** — no worked example. Just one-liners.

---

## Section 3 — Recommended consolidation (for next 17h)

### KEEP AS-IS — DO NOT TOUCH
1. `04_CHEATSHEET_A4.md` — print this and re-read it 5×.
2. `05_MOCK_EXAM_PAPER.md` + `06_MOCK_EXAM_SOLUTIONS.md` — do the mock cold this evening, then read solutions. **Highest ROI activity in next 17h.**
3. `09_COMPUTATION_DRILLS.md` — re-do Ex1 (VI), Ex2 (PI), Ex11 (Shapley), Ex12 (Core) under timer.
4. Tier S coverage in revision kit — solid.

### SKIP / DO NOT RE-READ (already in cheatsheet)
- `02_DAILY_PLAN.md` (470 lines, daily schedule — historical, useless now)
- `03_PRIORITY_MAP.md` (already executed — don't re-strategize)
- `01_PAST_EXAM_HUNT.md` (informational, no new content)
- `08_FLASHCARDS.csv` — only useful for commute/passive review; not for last 17h
- `SC4003_Revision_Kit.txt` full read — too verbose. Spot-read for any topic flagged ⚠ above.
- `SC4003_Exam_Study_Guide.docx` — 90% duplicate of the revision kit; pick one.

### COMPRESS / RE-WRITE (for the gaps)
1. **One-page Voting addendum** — write 5 lines: Plurality vs Borda vs Sequential vs Condorcet, plus ONE Condorcet cycle example (e.g., 3-voter A>B>C / B>C>A / C>A>B → cycle), plus the IIA-violation Borda example already in Mock Q4c.
2. **One-page M9 LLM-vs-Agent** — 4 differences (statelessness, tools, memory, planning), 4 components, 2-line RL connection.
3. **One worked decision network** — pick T3.2 used-car and write out prior-EU, posterior-EU, VOI computation in 10 lines.
4. **One non-degenerate exponential-utility R solve** — quick worked example (e.g., indifferent between $30 and 50/50 lottery over $0/$100, solve for R).

These four addenda together = ~1 page each = 1 hour to write. Adds covers all the ⚠ items.

---

## Section 4 — iPad notes inventory

Located at `~/Downloads/SC4003_iPad/`. Total ~14 PDFs, ~50 MB.

| Folder | Files | Sizes | Notes |
|---|---|---|---|
| `00_START_HERE/` | `00_README.pdf` (455 KB), `SC4003_Exam_Study_Guide.pdf` (1.1 MB), `SC4003_Revision_Kit.pdf` (2.5 MB) | 4 MB | Read READ ME first |
| `01_Priority_and_Plan/` | `02_Daily_Plan_11days.pdf` (1.1 MB), `03_Priority_Map.pdf` (157 KB), `10_Crash_Plan_48hr.pdf` (176 KB), `11_Exam_Day_Kit.pdf` (192 KB) | 1.6 MB | Crash plan + exam day kit are the only ones still relevant |
| `02_Cheatsheet_PRINT_ME/` | `04_Cheatsheet_A4.pdf` (256 KB) | 256 KB | **PRINT THIS NOW** |
| `03_Mock_Exam/` | `05_Mock_Exam_Paper.pdf` (161 KB), `06_Mock_Exam_Solutions.pdf` (428 KB) | 589 KB | **Do paper, then check solutions** |
| `04_Practice/` | `07_Quiz_Bank_80Q.pdf` (155 KB), `08_Anki_Import_Guide.pdf` (68 KB), `09_Computation_Drills.pdf` (251 KB), `Flashcards_Anki.csv` (13 KB), `Flashcards_readable.pdf` (148 KB) | 635 KB | Drills are the must-do; flashcards = passive only |
| `05_Past_Patterns/` | `01_Past_Exam_Patterns.pdf` (103 KB) | 103 KB | Skim once if curious |
| `06_Lecture_Slides/` | M0, M1, M2, M3 (deck + Bratman paper), M6, M7, M8.1, M8.2, M8.3, M8.4, M9, MAS Review | 33 MB | M9_Agentic_AI.pdf (8.5 MB!) and M8.3 only added 2026-04-21 — likely under-studied |
| `07_Tutorials/` | `Tutorial_1_to_5.pdf` (683 KB) | 683 KB | T4 + T5 are highest-value — re-do cold |
| `08_Assignments/` | Assignment 1 spec + submission, Assignment 2 spec + submission | 1.7 MB | CA1 is the canonical PI/VI question — review your own submission as memory aid |

**iPad priority load (just these for the bus / waiting room):**
1. `02_Cheatsheet_PRINT_ME/04_Cheatsheet_A4.pdf`
2. `03_Mock_Exam/06_Mock_Exam_Solutions.pdf`
3. `06_Lecture_Slides/_MAS_Review_LECTURER_HINTS.pdf`
4. `01_Priority_and_Plan/11_Exam_Day_Kit.pdf`

---

## Section 5 — BLIND SPOTS (zero or near-zero coverage)

These are topics where the kit has **no worked example** despite being on the lecturer's red list or in tutorials. Must be added in next 17h.

### CRITICAL (likely on exam, weak coverage)

1. **Module 9 (AI Agent / LLM-vs-Agent / RL).** Only 5 marks of content, all in Mock Q4d. PDF (`M9_Agentic_AI.pdf`, 8.5 MB) was downloaded but apparently never deeply read. **Risk:** if Q4 has 8-10 marks on M9 components, expect to lose 3-5 marks. **Action:** spend 30 min reading the slides + write 1-page addendum.

2. **Module 8.3 Voting — full worked Condorcet paradox.** The cheatsheet has a 4-row table, the mock has 1 Borda example. Missing: a worked sequential-majority election with agenda manipulation, a Condorcet 3-cycle. **Action:** spend 30 min on the M8.3 PDF + worked cycle.

3. **Decision networks with value-of-information (T3.2 used-car style).** Defined in the kit but never fully solved. T3 is in the lecturer's tutorial set. **Risk:** if Q1 has a 10-mark VOI sub-question, this is hard to fake. **Action:** open Tutorial 3 PDF + answer key, walk through used-car explicitly.

### MEDIUM (might appear, partial coverage)

4. **Combinatorial auctions / VCG worked example.** Just one-liners. Risk is low (probably MCQ-level), but if a 5-mark "compute VCG payment" appears, no template to follow.

5. **Exponential utility solve-for-R (non-degenerate T2.2b).** Drill Ex6 hits a degenerate case (R→∞). T2.2b in the actual tutorial is non-degenerate. **Action:** redo from Tutorial 2 PDF.

6. **Mixed NE in non-symmetric games.** Only 1 worked mixed NE (matching pennies). Battle-of-the-sexes type mixed NE not covered.

### LOW (likely safe to skip)

7. **Allais paradox / framing / ambiguity aversion** (M1 behavioral econ). Listed as terms only. Probably MCQ-fodder at most.

8. **Subsumption / PRS / Touring Machines** (M4). Lecturer confirmed NOT tested — confirmed safe to skip.

9. **Coordination mechanisms beyond CNP** (social norms, JPG, mutual modeling). Brief mentions only. If asked, fall back to MAS Review terminology.

---

## Recommended T-17h plan (overrides existing daily plan, which is now obsolete)

```
NOW (10:30) → 12:00  Mock exam closed-book (2h timer, simulate real conditions)
12:00 → 13:00         Lunch + read Mock solutions, mark errors
13:00 → 14:30         Re-do Computation Drills Ex1, Ex2, Ex11, Ex12 under timer
14:30 → 16:00         BLIND-SPOT ADDENDA: write 1 page each for M8.3 (Condorcet), M9 (LLM/components), Decision Network VOI, Exp Utility R-solve
16:00 → 17:30         Re-read Cheatsheet 3× + spot-read Revision Kit for any ⚠ items still shaky
17:30 → 19:00         Dinner + walk + light flashcards (passive)
19:00 → 21:00         Final mock simulation: 4 cold questions (one from each Tier S module), 30 min each
21:00 → 22:00         Write a clean A4 cheatsheet by hand (memory consolidation > re-reading)
22:00                 STOP. Sleep. No new material.
04/30 morning         Re-read hand-written cheatsheet only. No PDFs.
```

---

## REPORT BACK

**(a) Overall quality:** **HIGH.** This is a top-decile revision kit. The cheatsheet is exam-grade, the mock paper is well-calibrated to NTU SCSE format, and the computation drills cover all Tier S compute. The student is in a far better position than "0 prior study + 17h" would suggest — the kit was built well in advance.

**(b) Top 3 blind spots:**
1. **Module 9 AI Agent / LLM-vs-Agent / RL.** Only 5 marks of content despite being lecturer-red-flagged. M9 PDF downloaded but apparently never read deeply.
2. **Module 8.3 Voting.** Cheatsheet has a placeholder table; only 1 worked Borda+IIA example. No worked Condorcet cycle, no sequential-majority example.
3. **Decision networks with Value of Information (T3.2-style).** Defined only; no worked example. If Q1 has a VOI sub-question, this is hard to recover.

**(c) Word count of file written:** ~1,950 words / ~225 lines.

**File path:** `/Users/studentpang/Desktop/NTU study/Y4S2/SC4003 Intelligent Agents/exam-prep/07-existing-prep-inventory.md`
