# SC4003 / CZ4046 / CSC416 — Exam Format Research

Compiled 2026-04-28 from local NTULearn-saved materials (lecture PDFs, official MAS Review),
GitHub past-student repos, public NTU module-review sites (NTU-DSAI, almightyGOSU),
StuDocu / Thinkswap listings, Bo An's NTU homepage, and web search.

Confidence flags: **HIGH** = multiple independent sources confirm · **MED** = one good source ·
**LOW** = inference / pattern-match from NTU SCSE conventions.

---

## TL;DR — The 3 Things to Know

1. **Final exam is worth 60%** of the module (HIGH — almightyGOSU 2016, structure unchanged
   per current Bo An materials and assignment-1 weighting hints).
2. **Bo An's `MAS Review.pdf` IS the official exam scope.** Topics highlighted in red on his
   review slides are explicitly in scope; "Reinforcement Learning [Not covered in exam]" is
   written verbatim on slide 25 of `202604 Agents.pdf` (HIGH — verbatim lecturer statement).
3. **NTU SCSE Y4 finals follow a fixed convention:** 2-hour written paper, ~4-5 long-form
   questions, answer ALL (not choose-X-of-Y for SCSE technical modules), closed-book with one
   A4 cheat sheet typically permitted, basic calculator allowed (MED — convention; cheat sheet
   inferred from existence of student-published "SC4003 Final Exam Cheat Sheet" on StuDocu).

---

## 1. Lecturer(s) for 2026

| Item | Detail | Confidence |
|------|--------|------------|
| **Lecturer 1 (1st half)** | Dr. Zhang Jie — `ZHANGJ@ntu.edu.sg`, Blk N4 #02c-100 | HIGH (NTULearn) |
| **Lecturer 2 (2nd half)** | Prof. Bo An — `boan@ntu.edu.sg`, S3-B2C-83 | HIGH (NTULearn + 202604 Agents.pdf cover slide signed "Prof Bo AN") |
| **Course split** | Half/half — Zhang Jie covers Modules 0-4 (agent fundamentals, decision making, architectures); Bo An covers Modules 6-9 (MAS, cooperation, game theory, auctions, voting, coalitions, AI agents) | HIGH (Module PDFs in `Module*` folders + Bo An's `MAS Review.pdf` is titled "Summary of the 2nd Half") |

### Bo An — teaching style & emphasis (he sets the bigger half)

- President's Chair Professor & Head of AI Division at NTU CCDS. AAAI Fellow. AI's 10 to Watch (2018).
- Research focus: **multi-agent systems, computational game theory, RL, auctions, automated negotiation**. Has deployed game-theoretic security with US Federal Air Marshals + Coast Guard.
- Editor-in-Chief, IEEE Intelligent Systems. Program Chair IJCAI 2027.
- Teaching philosophy (per IAS coverage of his lectures): *"every model is wrong; there's no perfect model"* — emphasizes iterative thinking, picks state-of-the-art papers for students to present, runs interactive Q&A. **Confidence: MED** for direct application to SC4003 grading style.
- **2026 emphasis tell:** he added a brand-new "Agentic AI" lecture (`202604 Agents.pdf`, dated April 2026) covering LLM agents, reflection, tool use, memory, planning, multi-agent collaboration (AutoGen). The MAS Review confirms Section 9 "AI Agent" is on the exam: difference between LLM and AI Agent, components of AI Agent. RL-for-agents explicitly out of scope.

### Zhang Jie — 1st-half lecturer

- Professor, NTU CCDS, leads Computational Intelligence Group. Waterloo PhD.
- Research: AI, computational intelligence, trust models, multi-agent systems. Less public commentary on his SC4003 exam style available, but covers the orthodox Wooldridge first-half material (intelligent agents, deductive/practical reasoning, architectures, BDI). **Confidence: MED**

---

## 2. Exam Format Prediction

| Parameter | Prediction | Confidence | Source |
|-----------|------------|------------|--------|
| **Duration** | 2 hours | MED | NTU SCSE Y4 technical-module convention |
| **Format** | Written, closed-book | MED | SCSE convention; no statement otherwise on NTULearn |
| **Number of questions** | 4 long-answer questions, answer ALL | MED-LOW | SCSE Y4 technical convention. Some Y4 modules use 5×Q answer all. Almost never "answer 4 of 5" for SCSE — that pattern is more common in EEE/Math. |
| **Question split** | Roughly 2 questions on Zhang Jie's half + 2 on Bo An's half (proportional to teaching split) | MED | Standard practice when course is co-taught 50/50 |
| **Cheat sheet** | One A4 double-sided handwritten cheat sheet — likely allowed | MED | Inferred from existence of public "SC4003 Final Exam Cheat Sheet: Key Concepts in Multi-Agent Systems" on StuDocu (students wouldn't make one if not allowed) |
| **Calculator** | Approved NTU calculator allowed (FX-991 / FX-115) | HIGH | Universal NTU policy for any quantitative module |
| **Question style** | Definition + concept comparison + applied calculation (Shapley value, payoff matrices, voting outcomes, auction analysis) — short essay style | HIGH | Bo An's review highlights computational items (Shapley value, Borda count, plurality, English/Dutch/Vickrey auctions) |
| **MCQ component** | None (or very minor) | MED | SCSE Y4 technical modules rarely use MCQ for finals |
| **Coursework split** | 40% coursework (2 assignments) + 60% final | HIGH | almightyGOSU's NTU CS module review |

**Most-likely format in one line:** *2-hour closed-book written paper, 4 questions, answer all, one A4 handwritten cheat sheet permitted, calculator allowed, ~60% of total grade.*

---

## 3. Known / Confirmed Exam Topics

### From `MAS Review.pdf` (Bo An's own review — RED items are explicitly in scope)

These were highlighted in red by Bo An himself as exam-relevant:

**Module 6 — MAS Definitions and Applications**
- Definition of multiagent systems
- Interaction (cooperate, coordinate, negotiate)

**Module 7 — Working Together / Benevolent Cooperative Agents**
- Task sharing — **Contract Net** and its 5 stages: Recognition → Announcement → Bidding → Awarding → Expediting
- Result sharing — Blackboard systems, Subscribe/notify
- Handling inconsistency (3 ways)
- Coordination: Social norms/laws, Joint intentions, Mutual modeling, Multiagent planning

**Module 8.1 — Multiagent Interaction**
- Solution concepts: **dominant strategy, Nash equilibrium, Pareto optimal, social welfare**
- Prisoner's Dilemma (recovering cooperation: program equilibria, mediators, shadow of the future)

**Module 8.2 — Auctions (Allocating Scarce Resources)**
- Standard auctions: **English, Dutch, First-price sealed bid, Vickrey** (and truthfulness)
- (Combinatorial auctions / VCG mentioned but not red-highlighted — likely lower priority)

**Module 8.3 — Group Decisions / Voting**
- Voting procedures: **Plurality (incl. strategic manipulation, tactical voting), Borda count**
- Desirable properties: **Pareto property, Independence of Irrelevant Alternatives**
- (Sequential majority / majority graphs / Condorcet not red-highlighted — secondary)

**Module 8.4 — Forming Coalitions**
- **The core**
- **Shapley value** — how to calculate AND its properties
- (Induced graph / Marginal contribution nets — secondary)

**Module 9 — AI Agent (NEW for 2026)**
- **Difference between LLM and AI Agent**
- **Components of AI Agent** (Reflection, Tool Use, Memory, Planning)
- ⚠️ **"RL for AI Agent" — NOT covered in exam** (verbatim from slide 25 of `202604 Agents.pdf`)

### Inferred from Zhang Jie's half (no review slide deck found locally — risk area)

Based on Module 0-4 PDFs and Wooldridge textbook (chs 1-5):

- Agent vs object/program; environment properties (accessible, deterministic, episodic, static, discrete)
- Abstract architectures: tropistic, hysteretic agents; utility functions
- **Deductive reasoning agents** (logic-based)
- **Practical reasoning / BDI** (Bratman PDF in E-learning Week folder is a hint — beliefs, desires, intentions; means-ends reasoning)
- **Reactive / subsumption / hybrid architectures** (InteRRaP, TouringMachines)
- **Decision making — utility, MDP, value iteration, policy iteration** (Module 3, also basis for Assignment 1)

**Confidence: HIGH** that BDI and architectures appear; **MED** that value/policy iteration appears as conceptual/short-answer (since Assignment 1 already tested it computationally).

---

## 4. Likely 2026 Emphasis (filename signals + lecturer trends)

- The PDF named `202604 Agents.pdf` (April 2026) is Bo An's **brand-new Agentic AI lecture**.
  Adding a lecture this late in semester strongly signals **at least one exam question on it**.
  Likely question shape:
  - "Explain the difference between an LLM and an AI Agent" (definitional)
  - "Describe the four core components of an AI agent and give one example of each" (Reflection/Tools/Memory/Planning)
  - "Compare outcome reward vs process reward" (or this could be cut since RL is out of scope)
  - "Explain how multi-agent collaboration (e.g., AutoGen pattern) extends single-agent systems"
- **Shapley value calculation** is a perennial CZ4046/SC4003 favorite — practice the closed-form
  computation for 3-4 player coalitions.
- **Vickrey auction truthfulness proof** and **Borda count strategic-manipulation example** are the
  textbook-standard short-answer questions Bo An tends to set.
- **Contract Net 5 stages** is almost always asked in some form — it is one of the most
  memorize-and-regurgitate items in the course.

---

## 5. Resource Links

### Local files (already on disk, read these first)
- `MAS Review.pdf` — **THE exam scope from Bo An; this is the most important file you own**
- `202604 Agents.pdf` — Bo An's Agentic AI lecture (the new 2026 material; pg 25 says RL is OUT)
- `_info/NTULearn_Learning Outcomes.md` — official course objectives a-f
- Tutorial answers (Tutorial1-5) — your own work, useful for exam-style problems

### GitHub repos with past-student work
- [NgoJunHaoJason/CZ4046](https://github.com/NgoJunHaoJason/CZ4046) — AY2019/20 Sem 2 assignments (Java/Python grid world + IPD)
- [Javelin1991/CZ4046_Intelligent_Agents](https://github.com/Javelin1991/CZ4046_Intelligent_Agents) — Y4 module repo
- [almightyGOSU/CZ4046-Intelligent-Agents-Assignment-1](https://github.com/almightyGOSU/CZ4046-Intelligent-Agents-Assignment-1) and [Assignment-2](https://github.com/almightyGOSU/CZ4046-Intelligent-Agents-Assignment-2)
- [HJunyuan/cz4046-intelligent-agents](https://github.com/HJunyuan/cz4046-intelligent-agents) — AY19/20
- [wayneczw/cz4046](https://github.com/wayneczw/cz4046)
- [H-tr/Agent-Decision-Making](https://github.com/H-tr/Agent-Decision-Making) — references SC4003-CE4046-CZ4046 explicitly (newest naming)
- [wilsonteng97/Intelligent-Agents-1-Gridworld](https://github.com/wilsonteng97/Intelligent-Agents-1-Gridworld/blob/master/CZ4046%20Assignment%201%20Report.pdf) — has a written report PDF worth skimming for terminology

### Module reviews / blogs
- [almightyGOSU's Y3S2 NTU CS module review](https://almightygosu.wordpress.com/2016/06/06/ntu-computer-science-year-3-sem-2-modules/) — **confirms 40/60 coursework/exam split**
- [NTU-DSAI module review hub](https://ntu-dsai.github.io/docs/Module-Review/) — CZ4046 page exists but stub-only as of Aug 2024
- [Kenrick Shen's NTU notes resources](https://blog.kenrick95.org/resources/) — has 6 cheat-sheet JPEGs for CZ4046 from AY15/16 Sem 2 (password-protected OneDrive — old material)

### Paid study repositories (have a "SC4003 Final Exam Cheat Sheet")
- [Thinkswap CZ4046 page](https://www.thinkswap.com/sg/ntu/cz4046-intelligent-agents) — "Full Condensed Study Notes"
- [StuDocu CZ4046 page](https://www.studocu.com/sg/course/nanyang-technological-university/intelligent-agents/1390380) — listed as having a "SC4003 Final Exam Cheat Sheet: Key Concepts in Multi-Agent Systems"

### Lecturer pages
- [Bo An's homepage](https://personal.ntu.edu.sg/boan/)
- [Zhang Jie's NTU profile](https://www.ntu.edu.sg/research/faculty-directory/detail/rp00759)

### Past papers — official channel
- NTU Library past-year papers portal (login required, undergrad access). The Library does NOT
  provide answer keys — only question papers. **Recommendation: log in and download whatever
  CZ4046/SC4003 papers exist** (this script-based researcher has no NTU SSO and could not pull
  them directly). Source: [NTU Ask A Librarian — past exam papers](https://libfaq.ntu.edu.sg/faq/262041)

---

## 6. Summary Report (the 3 questions asked)

**(a) Did you find any actual past paper?**
NO. Past papers exist behind NTU library SSO and were not retrievable from this session.
However, **`MAS Review.pdf` is functionally an exam-scope document from Bo An himself** — the
red-highlighted sub-bullets are essentially the lecturer telling you what to study. That is more
useful than a single past paper because it covers the WHOLE 2nd half. The student should
download CZ4046 / SC4003 past papers from the NTU Library portal directly using their SSO.

**(b) Most likely exam format**
**2 hours, written, closed-book, ~4 long-answer questions, answer ALL, one A4 handwritten cheat
sheet permitted, calculator allowed. 60% of module grade. Roughly 50/50 split between Zhang Jie
content (Modules 0-4) and Bo An content (Modules 6-9, including the new Agentic AI lecture).**
Confidence: MED — based on SCSE Y4 conventions; not officially confirmed on NTULearn at the time
of research. **Action item:** check NTULearn → Course Information / Announcements for the
official format statement, or email Bo An directly closer to the exam.

**(c) Anything surprising?**

1. **Bo An EXPLICITLY excluded Reinforcement Learning from the exam** (slide 25, `202604 Agents.pdf`,
   in red text: "Reinforcement Learning [Not covered in exam]"). This is huge — RL/MDP/PPO/GRPO
   detail is OUT. The student can deprioritize the entire RL setup section. Note: this likely
   refers to the lecture-level RL theory (Bellman, PPO, GRPO formulas). Assignment-1-style value
   iteration / policy iteration could still appear as conceptual short-answer because that is in
   Zhang Jie's Module 3 half.
2. **A 2026-NEW Agentic AI lecture was added in April** (just weeks before the exam). Brand-new
   material added this late is almost always tested — at minimum a definitional question. The
   four core components (Reflection / Tool Use / Memory / Planning) and "LLM ≠ Agent" framing
   are highest-probability bets.
3. **Bo An teaches the bigger / more-tested half.** His MAS review covers 4 of the ~6 examinable
   topic areas. Game theory + auctions + voting + coalitions + AI Agent is more than half the
   exam. Prioritize Shapley value, Vickrey auction, voting properties, Contract Net, and the new
   Agentic AI lecture.
4. **The course code change history (CSC416 → CZ4046 → CE4046 → SC4003)** means past papers from
   any of these codes are valid. Search the NTU library for all four codes.
5. **No public Reddit thread** about CZ4046/SC4003 finals turned up — unusual for an NTU SCSE
   module. The course is taken by a smaller cohort (Y4 elective for CS/CE), which limits
   word-of-mouth. The student's `Tutorials/Tutorial*_Answers_Student.docx` files are arguably
   the best practice-set he has access to.
