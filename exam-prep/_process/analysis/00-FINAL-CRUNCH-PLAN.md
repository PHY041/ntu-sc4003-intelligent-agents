# SC4003 — FINAL CRUNCH PLAN (Empirical, T-30h)

**NOW: 2026-04-29 ~10:45.** **EXAM: 2026-04-30 17:00, Hall A-Foyer Nanyang Auditorium, Seat 6.**
**Format: 2h closed-book. 4 questions × 25 marks.**

This plan **OVERRIDES** all earlier plans. Built from 5 years of past-paper empirical analysis (`06-past-paper-analysis.md`) + existing prep inventory (`07-existing-prep-inventory.md`).

---

## §0 — The Single Most Important Insight

**80 of 100 marks come from ~6 highly predictable topic patterns.** Past 5 years prove it.

| Question | Topic (locked by 5-year evidence) | Marks |
|----------|-----------------------------------|-------|
| **Q1** | Grab-bag: Agent Control Loop + decision-theory + MAS objection + computing trends | 25 |
| **Q2** | **Decision network** (3 nodes + draw + EU compute) **OR Policy Iteration** | 25 |
| **Q3** | Mixed sub-parts: MAS application essay + auction-truthfulness + voting + coalition + (NEW) LLM | 25 |
| **Q4** | **Game theory matrix: DS (5) → NE (8) → Pareto (7) → SW (5)** — IDENTICAL STRUCTURE 5/5 years | 25 |

**Conclusion:** Drill these 6 patterns under exam conditions, and you bank ~80 marks before walking in.

---

## §1 — The Two Iron Laws

### Law 1: Q4 is FREE 25 marks if you drill the method

Q4 has appeared identically in **5 of 5** past papers (AY1819, AY2021, AY2122, AY2223, AY2324). Sub-parts: DS (5) → NE (8) → Pareto (7) → SW (5) = 25.

**Bo An never reuses numbers** — fresh matrix every year. **Drill the method, not the numbers.**

### Law 2: Decision network coffee-robot pattern is the highest-yield single drill

AY1819 and AY2324 used the **same 3-part Q2 structure** (10/6/9) with only drop probability and utility numbers changed. If decision network appears in 2425 (4.5/5 base rate), it'll likely be coffee-robot template again.

---

## §2 — Topics to SKIP entirely (do not waste a single minute)

These appear in **0 of 5 past papers** despite being in the syllabus:

| ❌ SKIP | Why |
|---------|-----|
| BDI architecture / brf-options-filter-plan | 0/5 hits |
| Subsumption / Brooks's theses / Mars Explorer | 0/5 hits — ignore my earlier "strongest essay" claim |
| AGENT0 / PLACA / commitment rules | 0/5 hits |
| Tileworld | 0/5 hits |
| Deductive reasoning agent (ρ, Δ, ⊢_ρ) | 0/5 hits |
| Value Iteration (only Policy Iteration is asked) | 0/5 hits |
| FIPA / KQML / Speech acts | 0/5 hits |
| Bo An's specific PD matrix (-1,-1)/(4,0)/(0,4)/(2,2) | 0/5 hits — fresh numbers every year |
| PD cooperation recovery (program equilibria, mediators, shadow of future) | 0/5 hits despite Bo An red-flagging it |
| 6 rationality axioms | 0/5 hits |

**This frees ~3 hours of prep time** that earlier plans wasted.

---

## §3 — Empirical Tier ranking (replaces earlier predictions)

### TIER 1 — CERTAIN (every year or close to)

| Rank | Topic | Hits | Marks/yr | Target |
|------|-------|------|----------|--------|
| 1 | **Q4 game theory matrix** | 5/5 | 25 | Drill 5+ matrices |
| 2 | **Decision network + EU compute** | 4.5/5 | 25 | Coffee-robot template |
| 3 | **MAS application essay (Q3a)** | 5/5 | 5-6 | Memorize 8-bullet generic list |
| 4 | **Auction truthfulness sub-part** | 5/5 | 5 | Vickrey + 1st-price + **3rd-price counter** |
| 5 | **Coalition / Shapley / Core sub-part** | 5/5 | 4-5 | Define + difference; Shapley applied to data |
| 6 | **Voting (Plurality / Borda / Pareto / manipulation)** | 5/5 | 5-10 | All 4 sub-types |

**Tier-1 alone = ~70-75 marks guaranteed.**

### TIER 2 — HIGH

| Rank | Topic | Hits | Notes |
|------|-------|------|-------|
| 7 | **Contract Net 5 stages + variants** | 4/5 | Missing in AY2324 → due back |
| 8 | **Agent Control Loop 5 steps** | 2/5 verbatim | Repeated 2021→2024; could repeat 2425 |
| 9 | **MAS-objection rebuttal** ("isn't it just X?") | 3/5 | Verbatim repeat 1819→2324 |
| 10 | **AI Agent / LLM-powered MAS** | 1/5 (NEW 2024) | High recency signal; Bo An's new red-flag lecture |
| 11 | **Policy Iteration full numerical** | 1.5/5 | 19-mk in AY2122; rotates with decision network |
| 12 | **Env property "Social" + 5 trends** | 1.5/5 verbatim | 4-mk freebie |

### TIER 3 — Watch-list (1-2/5)

- Bayes theorem in decision network (AY2223, 12 mk)
- MDP discount factor reasoning (AY2324)
- Reactive agent formal model (AY2223)
- Agent runs formalism (AY2122, 12 mk)
- Agents vs objects (AY1819)

---

## §4 — The single highest-confidence verbatim repeats for AY2425

These have repeated VERBATIM (or near-verbatim) across 5-year span — high probability of recurrence:

### 🔥 Top 5 verbatim-repeat candidates (memorize answers word-for-word)

#### #1 — Agent Control Loop 5 steps (2021 → 2024, repeats 2425?)

**Question:** "Clearly list the 5 steps of the Agent Control Loop." (10 marks)

**Answer (memorize):**
1. **Observe the world** — perceive environment via `see(e) → percept`
2. **Update internal state** — belief revision: `B := brf(B, percept)`
3. **Deliberate** — generate options: `D := options(B, I)`
4. **Filter** — commit to intentions: `I := filter(B, D, I)`
5. **Plan & Execute** — `π := plan(B, I)`, then `execute(π)`

#### #2 — Third-price auction non-truthfulness (2021 → 2024, repeats 2425?)

**Question:** "Consider a third-price auction where the winner submits the highest bid but pays the third-highest bid. Is it truthful? Explain." (5 marks)

**Answer:** No. Counter-example: true value v=10, others bid (12, 8).
- Truthful (b=10): you lose; utility = 0.
- Strategic (b=13): you win, pay 3rd-highest = 8; utility = 10−8 = 2 > 0.
∴ Overbidding strictly improves payoff in some cases → **not a dominant strategy**.

#### #3 — "Social" property + 5 trends (1819 → 2324, repeats 2425?)

**Question:** "What does the 'social' property mean? Which of the 5 trends in computing made it possible?" (4 marks)

**Answer:**
- **Social** = ability of an agent to interact with other agents (and humans) via agent-communication language to cooperate, coordinate, and negotiate.
- **Trend: Interconnection/connectivity** (computers becoming ubiquitously networked) — also Ubiquity supports it. Other 4 trends: Ubiquity, Intelligence, Delegation, Human-orientation.

#### #4 — Coffee-robot decision network (1819 → 2324, repeats 2425?)

**Question:** Given a utility table where decisions are (get coffee Y/N) and (clean up Y/N) with conditional drop probability p:
- (a) 3 node types + draw network (10 marks)
- (b) Should clean up if dropped / not dropped / didn't get coffee? (6 marks)
- (c) Should get coffee? Show steps. (9 marks)

**Method (always identical):** For each "should clean up" sub-question, just compare the 2 utility entries directly. For overall "should get coffee", compute EU(Yes) using nested optimal clean-up decisions, then compare to EU(No)=0.

#### #5 — "Difference between core and Shapley value" (1819 → 2223, repeats 2425?)

**Question:** "What's the difference between core and Shapley value?" (5 marks)

**Answer:**
- **Core** = stability concept. Set of payoff vectors where no coalition can profitably deviate. May be empty. Conditions: (a) Σxᵢ = v(N), (b) ∀S ⊆ N, Σᵢ∈S xᵢ ≥ v(S).
- **Shapley** = fairness concept. Single payoff vector based on average marginal contribution over all orderings. Always unique, always exists. φᵢ = Σ_S [|S|!(n−|S|−1)!/n!] · [v(S∪{i}) − v(S)].
- **Key:** Core may be empty (no stable allocation) but Shapley always assigns one. Shapley may not be in the core.

---

## §5 — Hour-by-hour 30-hour battle plan

### TODAY (April 29) — 6.25h focused study

#### 10:35–12:35 (2h) — COLD MOCK EXAM ⭐
- File: `~/Downloads/SC4003_Exam_Plan/05_MOCK_EXAM_PAPER.md`
- 2h timer, closed book, hand-write
- DON'T peek at solutions

#### 12:35–13:15 (40min) — Lunch + mark mock against solutions
- File: `~/Downloads/SC4003_Exam_Plan/06_MOCK_EXAM_SOLUTIONS.md`
- Mark errors in red. Categorize: arithmetic / formula / concept / time-out
- Note which Tier-1 topics need more drill

#### 13:15–14:30 (1h15) — **Q4 game theory drill** (highest-yield)
- Drill these 5 matrices from past papers (compute DS / NE / Pareto / SW for each, 15 min/matrix):
  - AY2324 Matrix 1: A:up (-2,-1)/(2,0); A:down (-1,0)/(1,-1)
  - AY2324 Matrix 2: A:up (0,-2)/(-1,0); A:down (-2,1)/(0,-1)
  - AY2122 Matrix 1: A:up (2,-4)/(-3,-2); A:down (1,1)/(-2,-4)
  - AY2223 (3×3): A:up (1,-1)/(-1,0)/(2,0); A:mid (3,1)/(0,2)/(1,1); A:down (2,2)/(-1,1)/(1,-1)
  - AY1819 Matrix 1: A:up (-1,0)/(2,1); A:down (0,2)/(1,-1)
- Solutions in `06-past-paper-analysis.md` §9 Drill 1

#### 14:30–15:45 (1h15) — **Decision network coffee-robot drill**
- Re-do AY2324 Q2 (full 25 marks) — **WITHOUT looking at the answer**
- Then re-do AY1819 Q2 (same template, different numbers)
- Compare your answers to `06-past-paper-analysis.md` §3.1 + §4.2
- Bonus: AY2223 Q2 (flu doctor — Bayes flavor) if time

#### 15:45–17:00 (1h15) — **Policy iteration full numerical**
- Drill AY2122 Q2 (the 19-mark question): 2-state {S, S'}, R(S)=3, R(S')=2, γ=0.5
- Solution in `06-past-paper-analysis.md` §9 Drill 3
- Practice writing each iteration step explicitly

#### 17:00–18:30 (1h30) — DINNER + walk + light flashcards
- File: `~/Downloads/SC4003_Exam_Plan/Flashcards_readable.pdf` on phone
- DO NOT study new material

#### 18:30–20:30 (2h) — **Full past paper attempt #1: AY2324** (most recent, highest signal)
- 2h timer, closed book
- Compare to past-paper-analysis Section 1 + §9 drills

#### 20:30–21:30 (1h) — Mark + correct + LLM/AI Agent prep
- Memorize the 8-bullet MAS-application essay list (`06-past-paper-analysis.md` §4.7)
- Memorize LLM-MAS specific 4 angles: planning + memory + tool-use + role specialization

#### 21:30–22:30 (1h) — **Hand-write cheatsheet from memory**
- Even though closed-book, the act of writing consolidates memory
- Topics to write: Q4 method · 4-auction table · Vickrey proof · Shapley formula · Core conditions · Borda formula · Plurality manipulation · Contract Net 5 stages · Agent Control Loop 5 steps · 8-bullet MAS list · 5 computing trends + Social property

#### 22:30 — **HARD STOP. Sleep. No more material.**

---

### TOMORROW (April 30) — Up to 9.5h

#### 07:00–07:30 — Wake + breakfast
#### 07:30–09:00 (1h30) — **Light review only** (read hand-written cheatsheet 3×)

#### 09:00–11:00 (2h) — **Drill the 5 verbatim repeats** (§4 above)
- Memorize each answer word-for-word
- Time yourself answering each in <5 min

#### 11:00–12:30 (1h30) — **Full past paper attempt #2: AY2122** (has policy iteration)
- 1h30 timer (compressed)
- Confirms policy-iteration pattern is locked in

#### 12:30–13:30 (1h) — Lunch + check answers + spot any new gaps

#### 13:30–14:30 (1h) — **Sub-part drills**:
- Voting: Plurality + Borda + Pareto + manipulation (write 5 sentences each)
- Coalition: Core check + Shapley conceptual
- Auction: 4-row table from memory
- MAS objection rebuttals (distributed-systems + social-science)

#### 14:30–15:30 (1h) — **Q4 speed drill**: 4 fresh matrices, 12 min each
- Generate or use AY1819+AY2122+AY2223+AY2324 matrices
- Goal: 12 min per matrix end-to-end

#### 15:30–16:00 (30min) — Final cheatsheet recall test (closed book)
- Recite from memory: Agent Control Loop 5 steps, Contract Net 5 stages, 4-auction table, Shapley properties, 8-bullet MAS list, social property + 5 trends

#### 16:00–16:30 (30min) — **STOP studying.** Pack: ID + 2 pens + calculator + watch
- Travel to Hall A-Foyer

#### 16:30–17:00 — Find Seat 6, settle, breathe

#### 17:00–19:00 — **EXAM**

---

## §6 — Exam-day execution playbook

### First 5 minutes (17:00-17:05): Don't write
- Read all 4 questions
- For each, mark: 🟢 instant-recall / 🟡 needs computation / 🔴 unsure
- Allocate time: 25-28 min/Q (4 × 28 = 112; 8-min buffer)

### Order of attack
1. **Q4 first** — guaranteed structure, banks 25 marks fast (target: 22 min, save 6 min for buffer)
2. **Q2 second** — likely decision network, follow the recipe (target: 25 min)
3. **Q1 third** — grab-bag, write whatever you have (target: 28 min)
4. **Q3 last** — hardest mixed bag, but each sub-part is small (target: 25 min)

### Per-question tactical
| Type | Tactic |
|------|--------|
| Named list (e.g., 5 stages) | Bullet point. 1 line per item. Don't write paragraphs. |
| Game-theory matrix | Show every cell comparison explicitly. NE: check each cell for unilateral deviation. Pareto: pair-compare against all higher-payoff cells. |
| Decision network | (a) 3 nodes definition + draw with arrows. (b) per-condition: list 2 utilities, pick max. (c) full EU(Y) vs EU(N) with explicit P × U products. |
| Computation (PI / Bayes / EU) | Every algebraic step on paper. Setup correct = 70% even if final wrong. |
| Essay (MAS application) | Use the 8-bullet template, pick 3-4, customize 1 line each to the year's app context. |

### Sanity checks before submitting
- Q4: NE means BOTH players don't want to deviate (check both rows AND cols)
- Decision net: probabilities sum to 1
- Shapley: Σ φᵢ = v(N)
- Bayes: posterior probabilities sum to 1
- Reread Q1 grab-bag last (often missed sub-parts)

---

## §7 — What to bring (pack tonight)

- ✅ Matric card ()
- ✅ 2 black pens + 1 backup
- ✅ Approved NTU calculator (FX-991 / FX-115) — verify batteries
- ✅ Watch (Hall may not have visible clock)
- ✅ Water bottle (allowed)
- ❌ **NO cheat sheet** (closed-book confirmed)
- ❌ NO phone in hall (off + bag)

Arrive at **16:30** to find Seat 6, settle, calm breathing.

---

## §8 — Confidence calibration

Based on empirical past-paper analysis:
- **High confidence in score floor of 65** if you complete this plan: drill Q4 + decision-net + the 5 verbatim repeats.
- **Realistic upper of 80-85** if past-paper drills go cleanly: Q4 ≥ 22/25, Q2 ≥ 20/25, Q3 ≥ 18/25, Q1 ≥ 18/25.
- **What kills it:** running out of time on Q4 (NEVER — start there); blanking on the coffee-robot 3-part structure; forgetting Σ φᵢ = v(N) sanity check on Shapley.

---

## §9 — Files to use (in priority order during study)

1. **`06-past-paper-analysis.md`** — THE source of empirical truth (this folder)
2. **`~/Downloads/SC4003_Exam_Plan/05_MOCK_EXAM_PAPER.md`** — cold mock
3. **`~/Downloads/SC4003_Exam_Plan/06_MOCK_EXAM_SOLUTIONS.md`** — solutions to mock
4. **`~/Downloads/SC4003_Exam_Plan/04_CHEATSHEET_A4.md`** — high-density formulas (memorize, don't bring in)
5. **`~/Downloads/SC4003_Exam_Plan/09_COMPUTATION_DRILLS.md`** — Ex11, Ex12 for Shapley conceptual
6. **`papers/ocr_AY2324.txt`** etc. — verbatim past papers
7. **`07-existing-prep-inventory.md`** — what's solid, what's blind-spot
8. `02-review-intel.md`, `05-cheat-sheet.md` — useful but less aligned with empirical evidence; consult only for §3 details

**DO NOT READ:** my earlier `00-MASTER-PLAN.md` and `00-CRUNCH-PLAN.md` — they were built before past-paper data was in.

---

## §10 — One thing only

If you only have time to do ONE thing in the next 17h, **drill Q4 game theory matrices**. 25 free marks, structurally locked, every year, 5 of 5 papers. Drill 6+ matrices until you can solve any 2×2 in 12 minutes. Done.

If you have time for two: add the **coffee-robot decision network** (AY1819 / AY2324). Same template, same 3 sub-parts, identical mark split.

If you have time for three: add **third-price auction** counter-example + **Agent Control Loop 5 steps verbatim** memorization. Both are 5-minute tasks for 15+ marks combined.

---

End. Empirical, ruthless, executable. Now go drill Q4.
