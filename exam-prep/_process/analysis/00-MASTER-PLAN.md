# SC4003 Intelligent Agents — Master Exam-Prep Plan

> ⚠️ **SUPERSEDED — see `00-CRUNCH-PLAN.md` for actual operational plan.**
> Exam confirmed: **30-APR-2026, 17:00-19:00, Hall A-Foyer Nanyang Auditorium, Seat 6.**
> Confirmed **completely closed-book — NO cheat sheet allowed.** All cheat-sheet content (`05-cheat-sheet.md`) becomes a memorization study guide, NOT a take-in-document.
> The 3-day plan below is replaced by a 6-hour crunch plan.

---

# (LEGACY — original 3-day plan, kept for reference)

**Built from 4 parallel research agents (synthesized 2026-04-28).**
Source intel: `01-module-map.md`, `02-review-intel.md`, `03-tutorial-patterns.md`, `04-exam-format-research.md`.

---

## TL;DR — Read this first

- **Format:** 2 hours, closed-book, ~4 long-answer questions, answer ALL, **one A4 double-sided handwritten cheat sheet permitted**, calculator allowed. 60% of grade.
- **Course split:** ~50% Zhang Jie (Modules 0-4: BDI, decision making, architectures) + ~50% Bo An (Modules 6-9: MAS, game theory, auctions, voting, coalitions, Agentic AI).
- **Hardest exclusion:** **NO RL.** PPO / GRPO / GAE / Bellman training loop = OUT (verbatim from slide 25 of 202604 Agents.pdf). Don't waste time on those formulas.
- **Highest-confidence single prediction:** **3-player Shapley value calculation** (95% confidence — red-flagged twice in Bo An's review).
- **Action item ONLY you can do:** log into NTU Library and pull past papers under all 4 codes: `SC4003`, `CE4046`, `CZ4046`, `CSC416`.

---

## Q1 — What did the agents find?

| Agent | Output | Key takeaway |
|-------|--------|--------------|
| Module Map | `01-module-map.md` | First-half topic structure (BDI / MDP / architectures) — see file |
| Review Intel | `02-review-intel.md` | Bo An's red-text emphasis = exam blueprint. 6 high-confidence predictions. |
| Tutorial Patterns | `03-tutorial-patterns.md` | 5 drill problems + 6 computation recipes. T4 (MDP/Policy iteration) = strongest. T5 (BDI essays) = weakest. |
| Exam Format Research | `04-exam-format-research.md` | 2h / 4 Qs / A4 cheat sheet allowed / 60% weight. Search past papers under 4 code names. |

---

## Q2 — Priority-ranked exam topics (the 80/20)

### Tier 1 — MUST drill (probability ≥ 80%)

| # | Topic | Module | Type | Confidence | Drill source |
|---|-------|--------|------|------------|--------------|
| 1 | **3-player Shapley value calculation** + 4 properties + Core | 8.4 | Computation | 95% | Build your own 3-player setup |
| 2 | **Vickrey truthfulness proof** + 4-auction comparison | 8.2 | Proof + table | 90% | Module 8.2 PDF |
| 3 | **Plurality (tactical voting) vs Borda** + Pareto/IIA | 8.3 | Computation + concept | 85% | §2.4 of 02-review-intel.md |
| 4 | **Bo An's PD matrix (-1,-1)/(4,0)/(0,4)/(2,2)** → DS, NE, Pareto, social welfare | 8.1 | Game-theory analysis | 80% | §2.1 of 02-review-intel.md |
| 5 | **Policy Iteration on small MDP** | 3 | Computation | HIGH (Tut 4 pattern) | Drill 5 of 03-tutorial-patterns.md |
| 6 | **VOI / sequential test decision** | 3 | Computation + Bayes | HIGH (Tut 3 pattern) | Drill 4 of 03-tutorial-patterns.md |

### Tier 2 — DEFINITELY memorize (probability 60-80%)

| # | Topic | Module | Type |
|---|-------|--------|------|
| 7 | **Brooks's Subsumption Architecture** (3 theses + 5 advs + 5 limits + Mars Explorer 5 rules) ⭐ Strongest first-half essay | 4 | Essay |
| 8 | **5 environment properties** (accessible/deterministic/episodic/static/discrete) + classify chess vs taxi | 2 | List + classify |
| 9 | **Horizontal vs vertical layering** (m^n vs m²(n-1) interaction count) | 4 | Compare + arithmetic |
| 10 | **Contract Net 5 stages**: Recognition → Announcement → Bidding → Awarding → Expediting | 7 | Memorization |
| 11 | **AI Agent 4 components**: Reflection, Tool use, Memory, Planning | 9 | Memorization + 1-line each |
| 12 | **LLM vs AI Agent** distinction | 9 | Definition |
| 13 | **Decision network EU computation** (Tut 3 Q1 pattern) | 3 | Computation |
| 14 | **Expected utility of agent runs** (Tut 1 Q4 pattern) | 1-2 | Computation |
| 15 | **Exponential utility U(x) = -e^(-x/R)** + indifference R | 2 | Computation |
| 16 | **BDI control loop** + deliberation vs means-ends | 4 | Essay |
| 17 | **Deductive agent algorithm** (ρ, Δ, ⊢_ρ) + 3 problems + 3 solutions | 4 | Essay |
| 18 | **AGENT0** (4 components + 3 message types + 3-part commitment rule) | 4 | Essay |
| 19 | **6 rationality axioms** (orderability, transitivity, continuity, substitutability, monotonicity, decomposability) | 3 | Easy 6-mark list |
| 20 | **Dennett's 3 stances** (physical, design, intentional) | 2 | Easy 3-mark list |

### Tier 3 — Skim only

- MAS definitions + applications (M6) — breadth question only
- Cooperative distributed problem-solving 3 stages (M7)
- Coordination mechanisms (social norms / joint intentions / mutual modelling) (M7)
- VCG / combinatorial auctions (M8.2) — black text in Review, lower priority
- Sequential majority elections / Condorcet's paradox (M8.3) — black text
- Induced graph / Marginal contribution nets (M8.4) — black text
- Multi-agent collaboration / AutoGen example (M9) — illustrative only

### Tier 0 — DO NOT STUDY

- Reinforcement Learning content from 202604 Agents.pdf Part II — explicitly excluded
- PPO clipped objective / GRPO / GAE / RL training loop / outcome vs process reward design
- FinAgent / Cradle case studies (research showcase, not testable)

---

## Q3 — Day-by-day study schedule

### Assumes 3 days × 8 hours = 24 hours total prep time.

If you have **less time**, drop in this order: (1) Tier 3 skim, (2) Day 3 hr 6-8 polish, (3) Day 1 morning architectures, (4) Day 2 voting deep dive.
If you have **more time**, expand drill counts and add past-paper attempts.

---

### Day 1 — Foundation + Bo An's heavy hitters (8h)

**Morning block (4h) — Lock down the 3 bombshell topics**

| Time | Task | Deliverable |
|------|------|-------------|
| 0:00–0:30 | Read `02-review-intel.md` end-to-end. Highlight Bo An's red items in your own copy. | Mental map |
| 0:30–2:00 | **Coalition / Shapley deep dive.** Read `Module 8.4 - Coalition formation.pdf`. Build a 3-player worked example FROM SCRATCH (e.g., v({1})=1, v({2})=2, v({3})=3, v({1,2})=5, v({1,3})=6, v({2,3})=7, v({1,2,3})=10). Compute φ₁, φ₂, φ₃ via both (a) all 6 permutations + average, (b) closed-form weights 1/3, 1/6, 1/3. Verify Σφᵢ = v(N). Write definition of Core, check if your φ is in Core. | 1 worked example, signed and dated |
| 2:00–3:30 | **Auctions deep dive.** Read `Module 8.2 - Auction.pdf`. Memorize the 4-auction comparison table from §4.1 of `02-review-intel.md`. Write out Vickrey truthfulness proof (case b > v, b < v, b = v) cleanly. One-line VCG. | Vickrey proof on paper, the 4-row table memorized |
| 3:30–4:00 | Self-test: close notes, draw the 4-auction table from memory + write Vickrey proof. | Pass/fail check |

**Afternoon block (4h) — Voting + Game Theory**

| Time | Task | Deliverable |
|------|------|-------------|
| 4:00–5:30 | **Voting deep dive.** Read `Module 8.3 - Voting.pdf`. Reproduce the Plurality-vs-Borda example from §2.4 of `02-review-intel.md`. Define Pareto property + IIA verbatim. Sketch one Condorcet paradox example (cyclic preferences). Identify a tactical-voting opportunity in a profile. | 1 worked profile, 2 definitions |
| 5:30–7:00 | **Game theory.** Read `Module 8.1 - Game theory foundation.pdf`. Drill Bo An's PD matrix (-1,-1)/(4,0)/(0,4)/(2,2): identify DS, NE, Pareto-optimal outcomes, social-welfare maximizer. Memorize "program equilibria + mediators + shadow of the future" as the 3-name cooperation recovery list. | Worked PD analysis |
| 7:00–8:00 | **Memorization grab-bag.** Contract Net 5 stages (drill). 3-stage cooperative distributed problem solving. AI Agent 4 components with 1-line definition each. LLM vs AI Agent in one paragraph. | Recite from memory |

---

### Day 2 — First half (Zhang Jie) + drill problems (8h)

**Morning block (4h) — MDPs and decision making**

| Time | Task | Deliverable |
|------|------|-------------|
| 0:00–1:00 | Read `01-module-map.md` for first-half overview. Skim `Module03 - Agent Decision Making/module03.pdf` and `Module04 - Agent Architecture/module04.pdf`. | Mental map |
| 1:00–2:30 | **Drill 5 from `03-tutorial-patterns.md` (Policy Iteration on 3-state MDP, 20 min).** Then build a variant: change γ to 0.9 (discounted), redo. Then build another: swap rewards. | 3 worked policy-iteration problems |
| 2:30–4:00 | **Drill 4 (VOI / sequential test, 18 min).** Then build a variant: add a second test t2 with different reliability. | 2 worked VOI problems |

**Afternoon block (4h) — Architectures essay drill**

| Time | Task | Deliverable |
|------|------|-------------|
| 4:00–5:30 | **Subsumption deep dive (highest-yield first-half essay).** Memorize Brooks's 3 theses + 5 advantages + 5 limitations + Steels' Mars Explorer 5 rules in priority order. Write a full mock essay answer (15 min, no notes). | 1 written essay |
| 5:30–6:00 | **Horizontal vs vertical layering compare.** Compute interaction counts for m=3, n=4 (horizontal=81, vertical=27) and m=4, n=3 (horizontal=64, vertical=48). | 2 numerical sub-Qs |
| 6:00–7:00 | **Drill 1 (EU of agent runs, 12 min) + Drill 3 (decision network EU, 10 min) + Drill 2 (R for indifference, 10 min, y/y⁵ trick).** | 3 worked problems |
| 7:00–8:00 | **BDI + deductive agent + AGENT0 essay drill.** Write out: BDI control loop V1 (verbatim 6 steps); brf, options, filter, plan signatures; deductive algorithm (ρ, Δ, Δ⊢_ρ Do(a)); AGENT0 4 components + 3 message types + 3-part commitment rule; 5 environment properties; 6 rationality axioms; Dennett's 3 stances. | 7 named-list items |

---

### Day 3 — Cheat sheet + past papers + polish (8h)

**Morning block (4h) — Build the A4 cheat sheet**

| Time | Task | Deliverable |
|------|------|-------------|
| 0:00–2:00 | **Hand-write A4 cheat sheet.** Use the layout in `05-cheat-sheet.md` (this folder). Front side: Bo An's half. Back side: Zhang Jie's half + grab-bag. Rule: if it's a formula or a named list, it goes on. If it's reasoning, leave it in your head. | 1 hand-written A4 sheet |
| 2:00–4:00 | **Pull past papers from NTU Library.** Search codes: SC4003, CE4046, CZ4046, CSC416. Download every paper available. If you find ≥1 paper: attempt it under exam conditions (closed-book, 2h, calculator only). If 0 papers: skip to extra drill problems. | 1 past-paper attempt OR 4 extra drill variants |

**Afternoon block (4h) — Polish + weak spots**

| Time | Task | Deliverable |
|------|------|-------------|
| 4:00–5:30 | **Re-attempt anything you got wrong** in past paper or in self-tests. Diagnose: was it a formula gap, a named-list gap, or a logic gap? Patch the cheat sheet accordingly. | Patched cheat sheet |
| 5:30–6:30 | **Speed drill: 4 questions in 90 minutes** (mimic exam pace = 22.5 min/Q). Pick: 1 Shapley, 1 Voting, 1 MDP/policy iteration, 1 BDI essay. | Pace verified |
| 6:30–7:30 | **Memorization final pass.** Recite from memory: Contract Net 5 stages, AI Agent 4 components, BDI 4 functions, 5 deductive agent problems, 3 cooperation-recovery names, Pareto/IIA definitions, the 4-auction table, Bo An's PD matrix. | Pass recall test |
| 7:30–8:00 | **Light read** of `Module 6 - Intro to MAS.pdf` and `Module 7 - Cooperative MAS.pdf` for any breadth-question definitions you might have missed. | Calm pre-exam mental state |

---

## Q4 — A4 cheat sheet design

See `05-cheat-sheet.md` (separate file) for the full layout you should hand-copy.

**Strategy:** the cheat sheet is for things that are short, dense, and verbatim — not for reasoning steps.

**Top picks for the cheat sheet (in priority order):**
1. Shapley value formula + n=3 weight table (1/3, 1/6, 1/3) + 4 properties + Core.
2. 4-auction comparison table + Vickrey truthfulness proof skeleton (b>v, b<v).
3. Bo An's PD matrix + Nash, Pareto, social welfare.
4. Borda formula (m-1, m-2, …, 0) + Plurality tactical voting + Pareto/IIA.
5. Contract Net 5 stages + CDPS 3 stages + Inconsistency 3 ways + Coordination 4.
6. AI Agent 4 components + LLM-vs-Agent + autonomy spectrum.
7. **Brooks's 3 theses + 5 advs + 5 limits + Mars Explorer 5 rules.**
8. **Horizontal m^n vs vertical m²(n-1) layering table.**
9. **5 environment properties + chess/taxi classification.**
10. **AGENT0 4 components + 3 msg types + 3-part commitment rule.**
11. BDI loop (V1 + brf, options, filter, plan).
12. Deductive agent algorithm + 3 problems + 3 solutions.
13. **6 rationality axioms (verbatim).**
14. Bellman / policy iteration recipe + Bayes inversion.
15. y/y⁵ substitution for indifference R.
16. Decision network EU recipe + VOI formula.
17. **Dennett's 3 stances + Agents-vs-Objects slogan.**

**Don't put on the sheet:** anything you already know cold. Use the space for the LEAST-confident items.

---

## Q5 — Memorization micro-drills (5 min each, repeat throughout the 3 days)

Set a timer. Recite without notes. If you get any wrong, redo until perfect.

1. Contract Net 5 stages, in order.
2. AI Agent 4 components, with 1-line definition each.
3. BDI loop 4 functions, with input/output of each.
4. 5 deductive agent limitations, with 1-line each.
5. 5 BDI loop problems + 1-line fix for each.
6. 4 standard auction types, with truthfulness flag for each.
7. 4 Shapley value properties, with 1-line each.
8. Pareto property and IIA definitions, verbatim.
9. Bo An's PD matrix from memory: write all 4 cells with payoffs.
10. 3 cooperation recovery names: program equilibria, mediators, shadow of the future.

---

## Q6 — Day-of-exam tactical advice

- **Walk in with the A4 cheat sheet, calculator, ≥2 pens.**
- **Read all 4 questions first** before starting. Allocate time pro-rata: 30 min/Q if all equal weight; if marks vary, time-allocate by marks.
- **Start with the Q you can do fastest** to bank confidence. Likely a definitions / named-list Q.
- **For computation Qs (Shapley, MDP, voting):** show every step. Examiners give partial credit on intermediate algebra; a wrong final answer with right setup gets ~70% of marks.
- **For essay Qs (BDI, AI Agent):** start with definitions, then bullet-list the named items, then 1 sentence of explanation each. Don't write paragraphs — the examiner is looking for the named items, not your prose.
- **If stuck:** write the formula or the named list anyway. You almost always get points for setup even without the answer.
- **Last 10 min:** re-read all answers; check arithmetic; verify Σφᵢ = v(N) for Shapley, Σ probabilities = 1 for any Bayes question.

---

## Q7 — What's NOT in this plan that you should also do

1. **Sleep 7+ hours each night.** Sleep deprivation costs more marks than 2 extra hours of cramming. Especially before Day 3.
2. **Eat / hydrate** during study breaks. Don't skip meals.
3. **30-second meditation** before the exam to reset attention.
4. **Calculator check** the night before — verify it's an NTU-approved model and batteries are good.
5. **Pen + spare** in your bag. Pencil too if any drawings (decision networks, payoff matrices, majority graphs).

---

## File index

- `00-MASTER-PLAN.md` (this file) — the day-by-day battle plan
- `01-module-map.md` — first-half module-by-module topic outline
- `02-review-intel.md` — Bo An's red-text intel + 6 highest-confidence predictions + worked examples
- `03-tutorial-patterns.md` — 5 drill problems + 6 computation recipes
- `04-exam-format-research.md` — exam format + lecturer info + past-paper sources
- `05-cheat-sheet.md` — the A4 sheet layout to hand-copy

---

End of master plan. Date: 2026-04-28. Total prep time assumed: 24h.
