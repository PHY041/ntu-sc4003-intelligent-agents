# SC4003 — Empirical Past-Paper Analysis (5 years: AY1819 → AY2324)

**Purpose:** Data-driven re-prioritization of the 17-hour study window. Replaces speculative tier rankings with empirical hit rates.

**Format constants across all 5 papers:**
- 4 questions, 100 marks total, 2 hours, closed-book
- Q1 = warm-up grab-bag of short answers (~25 marks across 4 sub-parts)
- Q2 = decision network OR MDP (~25 marks, almost always numerical)
- Q3 = MAS grab-bag (5 sub-parts × 5 marks = ~25 marks; usually CN + auction + coalition + voting + open-ended app-of-MAS)
- Q4 = game theory matrix (4 sub-parts: DS / NE / Pareto / social-welfare = 25 marks). **APPEARS IN ALL 5 PAPERS, IDENTICAL STRUCTURE.**

---

## Section 1 — Per-paper question-by-question breakdown

### AY1819 (Apr/May 2019)

| Q | Marks | Topic | Type | Verbatim/paraphrase |
|---|---|---|---|---|
| 1(a) | 6 | MAS-definition (objection rebuttal) | named-list | "Isn't a multi-agent system just a distributed/concurrent system?" Provide TWO arguments against. |
| 1(b) | 6 | env-properties + computing-trends | definition | "Social" property meaning + which of the 5 trends in history of computing made it possible. |
| 1(c) | 8 | agent-architecture (agents vs objects) | named-list | List FOUR main differences between agents and objects. |
| 1(d) | 5 | reactive-vs-state-based | compare-contrast | Main difference between purely reactive and state-based agent + scenario for state-based. |
| 2(a) | 10 | decision-network | draw-diagram | 3 node types + draw decision network (coffee robot, p=0.4 drop). |
| 2(b) | 6 | decision-network (conditional analysis) | compute | Should robot clean up if dropped / not dropped / didn't get coffee? |
| 2(c) | 9 | expected-utility | compute | Should robot get coffee? Show all calculation steps. |
| 3(a) | 6 | MAS-application (StarCraft) | essay | List + explain key MAS ideas to build StarCraft agent. |
| 3(b) | 5 | Contract-Net (leveled commitment) | definition | Benefits of leveled-commitment CN protocol. |
| 3(c) | 5 | auctions (first-price truthfulness) | proof | Why first-price auction is not truthful. |
| 3(d) | 5 | Shapley/Core | compare-contrast | Difference between core and Shapley value. |
| 3(e) | 4 | voting (manipulation) | definition | Explain manipulation in voting. |
| 4(a) | 5 | game-theory (dominant strategy) | compute | DS in 2 payoff matrices. |
| 4(b) | 8 | game-theory (Nash) | compute | NE in 2 payoff matrices. |
| 4(c) | 7 | game-theory (Pareto) | compute | Pareto-optimal in 2 payoff matrices. |
| 4(d) | 5 | game-theory (social welfare) | compute | Social-welfare max in 2 payoff matrices. |

**Q4 matrices:** Two 2×2 matrices. Matrix 1: A:up vs (-1,0)/(2,1); A:down (0,2)/(1,-1). Matrix 2: A:up (2,-2)/(-1,-1); A:down (1,1)/(-1,0).

---

### AY2021 (Apr/May 2021)

| Q | Marks | Topic | Type | Verbatim/paraphrase |
|---|---|---|---|---|
| 1(a) | 4 | MAS-definition (objection rebuttal) | named-list | "Isn't MAS all just Social Science?" Argument against. |
| 1(b) | 5 | optimal-vs-bounded-optimal-agent | compare-contrast | Optimal vs bounded-optimal agent + difference. |
| 1(c) | 10 | agent-control-loop | named-list | Clearly list the 5 steps of the Agent Control Loop. |
| 1(d) | 6 | agent-synthesis | definition | Two properties an agent synthesis algorithm should have, explain each. |
| 2(a) | 10 | decision-network | draw-diagram | 3 node types + draw network (Flat A vs B; bus stop p=0.5; value-increase p=0.6/0.4). |
| 2(b) | 15 | expected-utility | compute | EU of buying each flat; which to buy. Detailed steps. |
| 3(a) | 5 | MAS-application (COVID robots) | essay | Key MAS ideas for hospital robots interacting with humans. |
| 3(b) | 5 | Contract-Net | definition | Use CN to allocate tasks for mask production line. |
| 3(c) | 5 | auctions (third-price truthfulness) | proof | Is truth-telling DS in third-price auction? |
| 3(d) | 5 | coalition (core) | compute/define | v({1})=7, v({2})=13, v({1,2})=25. Explain core via this example. |
| 3(e) | 5 | voting (Borda + Pareto) | proof | Does Borda count satisfy Pareto property? |
| 4(a) | 5 | game-theory (DS) | compute | DS in 3×3 matrix. |
| 4(b) | 8 | game-theory (Nash) | compute | NE in 3×3 matrix. |
| 4(c) | 7 | game-theory (Pareto) | compute | Pareto in 3×3 matrix. |
| 4(d) | 5 | game-theory (social welfare) | compute | SW-max in 3×3 matrix. |

**Q4 matrix:** 3×3. A:up (4,2)/(4,3)/(5,2); A:mid (2,4)/(2,4)/(3,5); A:down (4,1)/(5,0)/(4,1).

---

### AY2122 (Apr/May 2022)

| Q | Marks | Topic | Type | Verbatim/paraphrase |
|---|---|---|---|---|
| 1(a) | 3 | decision-network | named-list | 3 node types in a decision network. |
| 1(b) | 4 | task-types (achievement vs maintenance) | definition | Achievement tasks vs maintenance tasks. |
| 1(c) | 6 | env-properties (static vs dynamic) | definition | Static vs dynamic + key property an agent needs in dynamic env. |
| 1(d) | 12 | agent-runs / expected-utility | compute | Env with 7 states + 2 agents Ag1/Ag2. (i) write all runs (6 mks). (ii) Calc expected utility of Ag1 and Ag2; which is optimal w.r.t. Env1 and U? (6 mks). |
| 2(a) | 6 | policy-iteration | named-list | Two main steps of policy iteration + purpose. |
| 2(b) | 19 | policy-iteration (MDP) | compute | 2-state MDP {S,S'}, R(S)=3, R(S')=2, γ=0.5, action a=noop, action b=flip. Show each iteration; find optimal policy. |
| 3(a) | 5 | MAS-application (supply chain) | essay | Key MAS ideas to improve disrupted post-COVID supply chain. |
| 3(b) | 5 | Contract-Net (main steps) | named-list | Main steps of Contract Net. |
| 3(c) | 5 | Vickrey truthfulness | proof | Why Vickrey auctions are truthful. |
| 3(d) | 5 | coalition (stability + fairness) | definition | Stability and fairness of a coalition structure. |
| 3(e) | 5 | voting (complexity to avoid manipulation) | definition | Idea of using complexity to avoid manipulation. |
| 4(a) | 5 | game-theory (DS) | compute | DS in 2 payoff matrices. |
| 4(b) | 8 | game-theory (Nash) | compute | NE in 2 payoff matrices. |
| 4(c) | 7 | game-theory (Pareto) | compute | Pareto in 2 payoff matrices. |
| 4(d) | 5 | game-theory (social welfare) | compute | SW-max in 2 payoff matrices. |

**Q4 matrices:** Matrix 1 (2×2): A:up (2,-4)/(-3,-2); A:down (1,1)/(-2,-4). Matrix 2 (3×2): A:up (4,0)/(0,6); A:mid (2,1)/(4,1); A:down (1,4)/(3,1).

---

### AY2223 (Apr/May 2023)

| Q | Marks | Topic | Type | Verbatim/paraphrase |
|---|---|---|---|---|
| 1(a) | 5 | computing-trends | named-list | List FIVE ongoing trends that led to MAS field. |
| 1(b) | 6 | individual-agents (when needed) | definition | Two situations where individual agents are required + example each. |
| 1(c) | 6 | reactive-agent (formal model) | draw-diagram | Functions see: E→Per, action: Per*→A. Diagram + behaviour explanation. |
| 1(d) | 8 | policy-iteration | named-list | Two main steps of policy iteration + purpose. |
| 2(a) | 3 | decision-network | named-list | 3 node types. |
| 2(b) | 8 | decision-network | draw-diagram | Draw the network (flu diagnosis: 1/1000 prior; symptoms 0.9 if flu, 0.05 if not; drug 0.6 shortens, $100 cost, $1000 benefit). |
| 2(c) | 12 | expected-utility (Bayes!) | compute | EU of administering / not administering drug if symptoms present. Apply Bayes' theorem. |
| 2(d) | 2 | decision-network | conclude | Should doctor administer? |
| 3(a) | 5 | MAS-application (Football) | essay | Key MAS ideas to build successful football team agents (Google Research Football). |
| 3(b) | 5 | Contract-Net (sub-contracting) | definition | Explain sub-contracting in CN + benefit. |
| 3(c) | 5 | Vickrey + combinatorial | proof | Can we apply Vickrey to bundles (combinatorial)? |
| 3(d) | 5 | Shapley/Core | compare-contrast | Difference between core and Shapley value. |
| 3(e) | 5 | voting (Plurality vs Borda) | compare-contrast | Difference between plurality and Borda. |
| 4(a) | 5 | game-theory (DS) | compute | DS in 3×3 matrix. |
| 4(b) | 8 | game-theory (Nash) | compute | NE in 3×3 matrix. |
| 4(c) | 7 | game-theory (Pareto) | compute | Pareto in 3×3. |
| 4(d) | 5 | game-theory (social welfare) | compute | SW in 3×3. |

**Q4 matrix:** 3×3. A:up (1,-1)/(-1,0)/(2,0); A:mid (3,1)/(0,2)/(1,1); A:down (2,2)/(-1,1)/(1,-1).

---

### AY2324 (Apr/May 2024) — MOST RECENT, HIGHEST SIGNAL

| Q | Marks | Topic | Type | Verbatim/paraphrase |
|---|---|---|---|---|
| 1(a) | 10 | agent-control-loop | named-list | Clearly list the 5 steps of the Agent Control Loop. |
| 1(b) | 7 | MDP / discount-factor | definition | Why discount factor in MDP utility? Effect if higher / lower? |
| 1(c) | 4 | env-properties + computing-trends | definition | "Social" property + which trend made it possible. |
| 1(d) | 4 | MAS-definition (objection rebuttal) | argument | "Isn't it all just Social Science?" Provide arguments against. |
| 2(a) | 10 | decision-network | draw-diagram | 3 node types + draw network (John/Jenny coffee, p=0.5 drop). |
| 2(b) | 6 | decision-network (conditional) | compute | Should John clean up if drops / didn't drop / didn't get coffee? |
| 2(c) | 9 | expected-utility | compute | Should John get coffee? Show all steps. |
| 3(a) | 6 | AI-Agent / LLM | essay | LLM-powered agent with planning/memory/tool-use. List 3 key MAS ideas to build successful LLM-powered MAS. |
| 3(b) | 5 | voting (manipulation) | definition | Explain manipulation in voting. |
| 3(c) | 5 | auctions (third-price truthfulness) | proof | Third-price auction: truthful? Explain. |
| 3(d) | 5 | voting (Pareto property) | definition | Meaning of Pareto property in voting. |
| 3(e) | 4 | Shapley (data pricing) | application | Can Shapley value be applied for data pricing? Explain. |
| 4(a) | 5 | game-theory (DS) | compute | DS in 2 payoff matrices. |
| 4(b) | 8 | game-theory (Nash) | compute | NE in 2 payoff matrices. |
| 4(c) | 7 | game-theory (Pareto) | compute | Pareto in 2 payoff matrices. |
| 4(d) | 5 | game-theory (social welfare) | compute | SW in 2 payoff matrices. |

**Q4 matrices:** Matrix 1 (2×2): A:up (-2,-1)/(2,0); A:down (-1,0)/(1,-1). Matrix 2 (2×2): A:up (0,-2)/(-1,0); A:down (-2,1)/(0,-1).

---

## Section 2 — Empirical frequency table (THE KEY DELIVERABLE)

Counting convention: **Full hit (1.0)** = topic dominates a question (≥10 marks); **Half hit (0.5)** = sub-part only.

| Topic | AY1819 | AY2021 | AY2122 | AY2223 | AY2324 | Hits | Total marks | Avg/yr | Stickiness |
|---|---|---|---|---|---|---|---|---|---|
| **Game theory matrix (DS+NE+Pareto+SW)** | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | **5/5** | 125 | 25.0 | **CERTAIN — Q4 every year, identical 4-part structure** |
| **Decision network (3 node types + draw)** | 1.0 | 1.0 | 0.5 | 1.0 | 1.0 | **4.5/5** | 50 | 10.0 | **CERTAIN — Q1(a) sub-part or Q2 main** |
| **Expected utility numerical** | 1.0 | 1.0 | 0.5 | 1.0 | 1.0 | **4.5/5** | 51 | 10.2 | **CERTAIN — paired with decision network or MDP run-utility** |
| **Contract Net** | 0.5 | 0.5 | 0.5 | 0.5 | 0 | **2/5** | 20 | 4.0 | Likely (4/5 yrs) — varies: leveled commitment / mask line / main steps / sub-contracting. **MISSED in 2324** → due back |
| **Auction truthfulness (Vickrey / 1st / 3rd price)** | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | **2.5/5** | 25 | 5.0 | **CERTAIN — appears every year; rotating among 1st/Vickrey/3rd** |
| **Voting (Plurality / Borda / Pareto / manipulation)** | 0.5 | 0.5 | 0.5 | 0.5 | 1.0 | **3/5** | 24 | 4.8 | **HIGH — appears every year, AY2324 had 2 sub-parts** |
| **Coalition / Shapley / Core** | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | **2.5/5** | 24 | 4.8 | **CERTAIN — appears every year as 5-mk sub-part** |
| **MAS application open-ended essay** (StarCraft / COVID-bot / SupplyChain / Football / LLM) | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | **2.5/5** | 27 | 5.4 | **CERTAIN — Q3(a) every year, topic is current-year hot AI** |
| **MAS-objection rebuttal** ("isn't it just X?") | 0.5 | 0.5 | 0 | 0 | 0.5 | **1.5/5** | 14 | 2.8 | Recurring (3/5) — distributed system / social science twice |
| **Agent Control Loop (5 steps)** | 0 | 1.0 | 0 | 0 | 1.0 | **2/5** | 20 | 4.0 | **HOT — repeated 2024 verbatim from 2021. May recur** |
| **Env properties (static/dynamic, social, etc.)** | 0.5 | 0 | 0.5 | 0 | 0.5 | **1.5/5** | 16 | 3.2 | Recurring sub-part. "Social" + 5 trends repeated 2× |
| **Reactive / state-based agent** | 0.5 | 0 | 0 | 0.5 | 0 | **1/5** | 11 | 2.2 | Watch-list (last seen 2023) |
| **Policy iteration** | 0 | 0 | 1.0 | 0.5 | 0 | **1.5/5** | 33 | 6.6 | **HIGH** — 25-mk in 2122, 8-mk in 2223. Heavy when present |
| **MDP / discount factor** | 0 | 0 | 0.5 | 0 | 0.5 | **1/5** | 26 | 5.2 | Watch-list (in MDP-flavor years only) |
| **Computing trends (5 ongoing)** | 0.5 | 0 | 0 | 0.5 | 0.5 | **1.5/5** | 14 | 2.8 | Recurring sub-part |
| **Agents vs objects** | 0.5 | 0 | 0 | 0 | 0 | **0.5/5** | 8 | 1.6 | Cold (last 2019) |
| **Agent synthesis (sound/complete)** | 0 | 0.5 | 0 | 0 | 0 | **0.5/5** | 6 | 1.2 | Cold (one-off 2021) |
| **Optimal vs bounded-optimal agent** | 0 | 0.5 | 0 | 0 | 0 | **0.5/5** | 5 | 1.0 | Cold (one-off 2021) |
| **Achievement vs maintenance tasks** | 0 | 0 | 0.5 | 0 | 0 | **0.5/5** | 4 | 0.8 | Cold (one-off 2122) |
| **Agent runs (formal Env: tuple)** | 0 | 0 | 1.0 | 0 | 0 | **1/5** | 12 | 2.4 | Watch-list (heavy when present) |
| **Individual-agent situations** | 0 | 0 | 0 | 0.5 | 0 | **0.5/5** | 6 | 1.2 | One-off 2223 |
| **Bayes theorem (in decision network)** | 0 | 0 | 0 | 1.0 | 0 | **1/5** | 12 | 2.4 | One-off 2223; could recur w/ medical decision-net flavor |
| **AI Agent / LLM-powered MAS** | 0 | 0 | 0 | 0 | 0.5 | **0.5/5** | 6 | 1.2 | **NEW 2024** — high signal for 2025 (Bo An's new red-flag) |
| **Shapley applied (data pricing)** | 0 | 0 | 0 | 0 | 0.5 | **0.5/5** | 4 | 0.8 | NEW 2024 — applied flavor of standard Shapley |
| **BDI architecture** | 0 | 0 | 0 | 0 | 0 | **0/5** | 0 | 0 | **NEVER APPEARED** despite being in syllabus |
| **AGENT0 / programming language** | 0 | 0 | 0 | 0 | 0 | **0/5** | 0 | 0 | **NEVER APPEARED** |
| **Tileworld** | 0 | 0 | 0 | 0 | 0 | **0/5** | 0 | 0 | **NEVER APPEARED** |
| **Subsumption / Brooks** | 0 | 0 | 0 | 0 | 0 | **0/5** | 0 | 0 | **NEVER APPEARED** |
| **Deductive reasoning agent** | 0 | 0 | 0 | 0 | 0 | **0/5** | 0 | 0 | **NEVER APPEARED** |
| **Prisoner's Dilemma cooperation recovery** | 0 | 0 | 0 | 0 | 0 | **0/5** | 0 | 0 | **Bo An emphasizes in red, but never tested as standalone** |
| **Value iteration** | 0 | 0 | 0 | 0 | 0 | **0/5** | 0 | 0 | **NEVER APPEARED** (only Policy Iteration) |

**Sorted by hit count:** Game theory matrix (5/5) > Decision network (4.5/5) > Expected utility (4.5/5) > Voting (3/5) > Auction truthfulness (2.5/5) > Coalition/Shapley (2.5/5) > MAS-application essay (2.5/5) > Contract Net (2/5) > Agent Control Loop (2/5) > Policy iteration (1.5/5) > MAS-objection rebuttal (1.5/5) > Env properties (1.5/5) > Computing trends (1.5/5) > [NEW] AI-Agent/LLM (0.5/5).

**The 5/5 lock:** Q4 game theory matrix is GUARANTEED. 25 marks free if you drill DS / NE / Pareto / SW.

---

## Section 3 — Recurring numerical setups (examiner reuse)

### 3.1 — "Coffee robot" decision network (AY1819 + AY2324, **identical structure**)

Both papers used the SAME problem template, just renumbered:
- AY1819: Robot owner, drop probability **0.4**, utility table with rows {No,No,No=0; No,No,Yes=20; Yes,No,No=100; Yes,No,Yes=-50; Yes,Yes,No=-100; Yes,Yes,Yes=-50}.
- AY2324: John/Jenny, drop probability **0.5**, utility table with rows {No,No,No=0; No,No,Yes=-20; Yes,No,No=80; Yes,No,Yes=-30; Yes,Yes,No=-100; Yes,Yes,Yes=-120}.

**Same exact 3 sub-questions verbatim** in both years:
1. (10 mks) 3 node types + draw decision network.
2. (6 mks) Should clean up if dropped / not dropped / didn't get coffee?
3. (9 mks) Should get coffee? Show steps.

**→ Highest-yield drill in the entire paper. If "decision network" appears in 2025, the format will likely be coffee-robot or doctor-flu.**

### 3.2 — Q4 game-theory matrix (5/5 papers, identical 4-part structure)

Sub-parts always: (a) DS 5-mk → (b) NE 8-mk → (c) Pareto 7-mk → (d) SW 5-mk = **25 marks**.

Pattern: **2 matrices in 1819/2122/2324** (each 2×2 or 2×3), **1 matrix in 2021/2223** (3×3). Either way, identical question phrasing.

Bo An's PD matrix (Review slide 7: (-1,-1)/(4,0)/(0,4)/(2,2)) has **NEVER appeared verbatim** in any past paper. He uses fresh numbers each year. Don't memorize numbers — memorize **method**.

### 3.3 — Third-price auction truthfulness (AY2021 + AY2324, **verbatim repeat**)

Both years: "Consider a third-price auction where the winner is the highest bidder, but he/she only pays the third highest bid. Is truth-telling still a dominant strategy? Briefly explain." (5 marks).

**This is the single most-likely-repeated question in 2025.** Bo An reused this verbatim after 3 years gap.

**Answer skeleton:** No. Counter-example: with v=10 and other bids (6, 8), bidding truthfully pays 6 (utility=4); bidding 11 pays 6 (same); but **bidding higher than 8 doesn't change anything** UNLESS you would otherwise lose. Better: with v=10 and bids (12, 8), truthful bid loses; but raising bid to 13 wins → pay third-price (=8) → utility=10−8=2 > 0. So **overbidding can strictly improve** → truth-telling is NOT a dominant strategy.

### 3.4 — Agent Control Loop 5 steps (AY2021 + AY2324, **verbatim repeat at 10 marks**)

"Clearly list the 5 steps of the Agent Control Loop." Same question, same marks. Repeated after 3 years.

**Answer (memorize):**
1. Observe the world / perceive environment
2. Update internal state (belief revision: see + brf)
3. Deliberate — generate options (option generation, options(B,I))
4. Filter / commit to intentions (filter(B,D,I))
5. Execute action selected by plan (plan + execute)

(Equivalent: B := brf(B, see(e)); D := options(B, I); I := filter(B, D, I); π := plan(B, I); execute(π).)

### 3.5 — "Social property + 5 trends" (AY1819 + AY2324, **verbatim**)

"One of the properties that an intelligent agent needs to have is 'social'. What does this property mean? Which of the five trends in the history of computing has made this property possible?" (4-6 mks, both years).

**Answer:** Social = ability to interact with other agents (and possibly humans) via communication, cooperation, coordination, negotiation. Trend: **Interconnection / connectivity / ubiquity** (computers becoming ubiquitously networked).

### 3.6 — MAS-objection "Isn't it just X?" (AY1819 distributed, AY2021 social-science, AY2324 social-science)

Three appearances. Pattern: name the objection, provide arguments against.

**Distributed-systems rebuttal:** MAS agents are autonomous + self-interested + may have conflicting goals; distributed systems assume cooperation. MAS deals with negotiation, encounters between self-interested agents, no central control.
**Social-science rebuttal:** MAS focuses on computational/algorithmic models; concrete protocols (Contract Net, auctions, Shapley); concerned with engineering systems, not just describing human behaviour.

### 3.7 — Coalition/Core/Shapley conceptual question (5/5 papers in some form)

- 1819: "Difference between core and Shapley value." (5 mks)
- 2021: v({1})=7, v({2})=13, v({1,2})=25. Explain core. (5 mks)
- 2122: "Stability and fairness of a coalition structure." (5 mks)
- 2223: "Difference between core and Shapley value." (5 mks, repeat of 1819)
- 2324: "Can Shapley be applied for data pricing?" (4 mks)

**Note:** A full numerical Shapley computation (3-player worked example) has **NEVER** appeared in 5 years, despite Bo An red-flagging "How to calculate" in the review deck. **Conceptual stickiness > numerical Shapley calculation in past papers.**

### 3.8 — Contract Net (4/5 papers)

- 1819: leveled commitment benefits.
- 2021: apply CN to mask production line.
- 2122: main steps of CN.
- 2223: sub-contracting in CN + benefit.
- 2324: ABSENT.

**5 stages:** Recognition → Announcement → Bidding → Awarding → Expediting. Bo An red-flags all 5 in review deck. **Memorize stages + 1 application + 1 variant (leveled commitment / sub-contracting).**

---

## Section 4 — "Definite" topics (≥3/5 years) — mini cheat-sheets

### 4.1 — Game theory matrix solutions (5/5)

**Definitions:**
- **Dominant strategy (i):** sᵢ such that uᵢ(sᵢ, s₋ᵢ) ≥ uᵢ(s'ᵢ, s₋ᵢ) ∀ s'ᵢ, ∀ s₋ᵢ. Strict if >.
- **Nash equilibrium:** strategy profile (s*₁,…,s*ₙ) s.t. no player can unilaterally improve: uᵢ(s*ᵢ, s*₋ᵢ) ≥ uᵢ(sᵢ, s*₋ᵢ) ∀ i, ∀ sᵢ.
- **Pareto optimal:** outcome (s) is PO if no other outcome makes someone strictly better off without making anyone strictly worse off.
- **Social welfare maximizer:** outcome maximizing Σᵢ uᵢ.

**Method (drill on AY2324 Matrix 1):** A:up (-2,-1)/(2,0); A:down (-1,0)/(1,-1).
- DS for A: row max. up: max(-2,2)=2 if right, but -2 if left; vs down: -1 if left, 1 if right. **Compare element-wise:** row up vs down: (-2 vs -1) → down better when B=left; (2 vs 1) → up better when B=right. **No DS for A.**
- DS for B: col max. left: max(-1,0)=0 (A=down); right: max(0,-1)=0 (A=up). Compare: B's left (-1, 0) vs right (0, -1): -1<0 if A=up → right better; 0>-1 if A=down → left better. **No DS for B.**
- NE: check each cell. (up,left)=(-2,-1): A wants to deviate down (-1>-2). Not NE. (up,right)=(2,0): A: 2 vs 1 → stay. B: 0 vs -1 → stay. **NE!** (down,left)=(-1,0): A: -1 vs -2 stay. B: 0 vs -1 stay. **NE!** (down,right)=(1,-1): A wants up (2>1). Not NE. **Two NEs: (up,right), (down,left).**
- Pareto: (up,right)=(2,0) — does any cell dominate? (-2,-1) no, (-1,0) no (2>-1 already), (1,-1) no. **PO.** (down,left)=(-1,0): does (up,right)=(2,0) dominate? 2>-1, 0=0 → weak dominance, so **(-1,0) NOT PO.** (up,left)=(-2,-1): dominated by (2,0). Not PO. (down,right)=(1,-1): dominated by (2,0). Not PO. **Only (up,right) is PO.**
- SW: (-2-1)=-3, (2+0)=2, (-1+0)=-1, (1-1)=0. **Max = (up,right) = 2.**

### 4.2 — Decision network (4.5/5)

**3 node types:**
1. **Chance node** (oval/circle) — random variable with conditional probability table.
2. **Decision node** (rectangle) — agent choice/action.
3. **Utility node** (diamond) — utility as function of parents.

**Steps for EU computation:**
1. Identify decision variable and its values.
2. For each value of decision: compute expected utility = Σ P(outcome|decision) · U(outcome).
3. Pick decision with max EU.

**Coffee robot template (AY2324):** Decision = get coffee {Y/N}, then nested decision = clean up {Y/N} (after observing dropped {Y/N}).

EU(get_coffee=Yes):
- P(drop)=0.5: best of (clean=Y: -120) vs (clean=N: -100) → -100. → contributes 0.5 × (-100) = -50.
- P(no drop)=0.5: best of (clean=Y: -30) vs (clean=N: 80) → 80. → contributes 0.5 × 80 = 40.
- Total: -50 + 40 = **-10**.

EU(get_coffee=No):
- No drop possible. Best of (clean=Y: -20) vs (clean=N: 0) → 0. → **0**.

**∴ Don't get coffee** (0 > -10).

### 4.3 — Expected utility / agent optimality (4.5/5)

**Standard EU formula:** EU(a|e) = Σ P(s'|a,e) · U(s')

**Agent-optimality formulation (AY2122-style):** EU(Ag|Env) = Σ_runs P(r|Ag,Env) · U(r). Optimal agent maximizes this.

### 4.4 — Voting protocols (3/5; sub-parts in all 5)

**Plurality:** 1 point to top-ranked candidate per voter, sum, max wins.
**Borda count (m candidates):** rank-i gets (m-i) points (so 1st = m-1, 2nd = m-2, …, last = 0). Sum across voters.

**Pareto property (voting):** if every voter prefers A>B, then social ranking has A>B. **Plurality satisfies. Borda satisfies.**

**Manipulation (tactical voting):** voter misrepresents preferences to obtain better outcome. Plurality: if your top can't win, switch your vote to your 2nd-best to block worst. Borda: easier to manipulate via burying.

**Avoiding manipulation by complexity:** Some voting rules (e.g., Single Transferable Vote, Kemeny) are **NP-hard to manipulate** — even if theoretically possible, computationally infeasible. So we use complexity as a barrier (Bartholdi-Tovey-Trick framework).

### 4.5 — Auction truthfulness (2.5/5; sub-parts in all 5)

| Auction | Truthful? | Why |
|---|---|---|
| English | Weakly | Bid up to your value, stop when you would lose money. |
| Dutch | No | Strategic shading of stop-time. |
| 1st-price sealed-bid | No | Optimal bid = E[2nd highest \| I'm highest] < v. |
| Vickrey (2nd-price sealed) | **YES** | b=v weakly dominant; b>v risks paying >v; b<v risks losing winnable auction. |
| 3rd-price | **NO** | Overbidding strictly helps in some cases (see § 3.3). |

**VCG (Vickrey-Clarke-Groves):** generalizes Vickrey to bundles/combinatorial. Each winner pays externality on others. **Truthful, but: combinatorial allocation is NP-hard, and VCG can have low revenue / counter-intuitive properties.**

### 4.6 — Coalition / core / Shapley (2.5/5; sub-parts in all 5)

**Coalitional game:** ⟨N, v⟩ where v: 2^N → ℝ, v(∅)=0.

**Core:** payoff vector x ∈ ℝⁿ in core iff (a) Σxᵢ = v(N) (efficient) AND (b) ∀S⊆N, Σᵢ∈S xᵢ ≥ v(S) (no coalition profitably defects). **Stability concept; can be empty.**

**Shapley value:** φᵢ(v) = Σ_{S⊆N\{i}} [|S|!(n-|S|-1)!/n!] · [v(S∪{i}) − v(S)].
Equivalent: average marginal contribution over n! orderings.

**4 properties:** Efficiency, Symmetry, Dummy/Null, Additivity.

**Difference between core and Shapley:**
- Core = **stability** (no group wants to deviate). Set of payoff vectors. May be empty.
- Shapley = **fairness** (each agent gets average marginal contribution). Always unique. Always exists.

**Worked example for 2021 setup (v({1})=7, v({2})=13, v({1,2})=25):**
- Core conditions: x₁ + x₂ = 25, x₁ ≥ 7, x₂ ≥ 13. So core = {(x₁, x₂) : 7 ≤ x₁ ≤ 12, x₂ = 25-x₁}. **Non-empty.**
- Shapley: φ₁ = ½[v({1})-v(∅)] + ½[v({1,2})-v({2})] = ½(7) + ½(25-13) = 3.5 + 6 = **9.5**. φ₂ = ½(13) + ½(25-7) = 6.5 + 9 = **15.5**. Sum = 25 ✓.

**Shapley for data pricing (AY2324):** Yes — treat each data contributor as a player; v(S) = utility of model trained on data subset S; Shapley value = fair payment to each contributor proportional to their marginal contribution. Computational issue: exponential in |N|; approximate via Monte Carlo sampling.

### 4.7 — MAS application essay (2.5/5; Q3(a) every year)

Pattern: 5-6 marks for "list and briefly explain a few key MAS ideas to build [current-year hot AI app]". Past topics:
- 2019: StarCraft
- 2021: COVID hospital robots
- 2022: post-pandemic supply chain
- 2023: Google Research Football
- 2024: LLM-powered MAS

**Key ideas to recycle (memorize 6-8 from this list):**
1. **Communication** (speech acts, KQML/FIPA-ACL, shared ontology).
2. **Cooperation / coordination** (joint intentions, mutual modelling, social norms, multi-agent planning).
3. **Negotiation** (Contract Net for task allocation; auctions for resource allocation).
4. **Game-theoretic strategy** (NE, dominant strategy, mechanism design for incentive-compatibility).
5. **Coalition formation** (Shapley payoff distribution, core stability).
6. **Voting / consensus** (decision aggregation when agents disagree).
7. **Reactive vs deliberative architecture trade-off** (real-time response vs strategic planning).
8. **Learning + adaptation** (reinforcement learning, opponent modelling).
9. **Imperfect information** (POMDPs, belief modelling).

For LLM-powered MAS specifically (AY2324): planning (deliberative), memory (persistent state), tool use (multi-agent capability sharing), role specialization (heterogeneous agents), communication via natural language, hierarchical task decomposition.

### 4.8 — Contract Net (2/5 full + 2/5 half)

**5 stages:**
1. **Recognition** — agent recognizes need to solve a problem it can't solve alone.
2. **Announcement** — manager broadcasts task announcement (eligibility, task, bid spec, expiration).
3. **Bidding** — potential contractors evaluate, submit bids (or none).
4. **Awarding** — manager selects best bid, sends contract; loser bids discarded.
5. **Expediting** — contractor performs task, returns result.

**Variants:**
- **Sub-contracting:** contractor itself becomes manager, decomposes received task, announces sub-tasks. Benefit: hierarchical task decomposition; recursive problem-solving; scalability.
- **Leveled commitment:** contracts breakable for a penalty. Benefit: handles dynamic environments; exploits new high-value opportunities; total welfare can improve even with both parties paying penalty.

---

## Section 5 — "Watch-list" topics (1-2/5 papers)

| Topic | Last seen | Likelihood for 2025 |
|---|---|---|
| Policy iteration (full numerical) | AY2122 (19 mks!) + AY2223 (8 mks definition) | **HIGH if MDP cycle returns**. Drill the 2-state R(S)=3, R(S')=2, γ=0.5 problem. |
| MDP discount factor reasoning | AY2324 (7 mks) | Medium — recently asked, may not repeat |
| Bayes theorem in decision net | AY2223 (12 mks) | Medium — rotates with simpler decision-net |
| Reactive agent formal model (see/action functions) | AY2223 | Medium |
| Agent runs (formal Env: tuple) | AY2122 (12 mks) | Medium — heavy when present |
| Optimal vs bounded-optimal | AY2021 | Low |
| Agent synthesis (sound/complete) | AY2021 | Low |
| Achievement vs maintenance tasks | AY2122 | Low |
| Agents vs objects | AY1819 | Low (cold) |

---

## Section 6 — NEW topics in AY2324 (highest signal for AY2425)

**These are the 2024 first-appearances — Bo An tends to recycle his recent additions:**

1. **AI Agent / LLM-powered MAS essay** (Q3(a), 6 mks) — replaces older "key MAS ideas" with explicit LLM/planning/memory/tool-use frame. **Likely to recur** as Bo An's review deck has a whole "Agentic AI" lecture (202604.pdf). **Memorize: planning + memory + tool-use + role specialization + multi-agent communication.**

2. **MDP discount factor explanation** (Q1(b), 7 mks) — first time this conceptual question appeared (vs prior MDP questions which were always full policy-iteration numerical). **Watch: may persist as conceptual MDP block.**

3. **Shapley value applied to data pricing** (Q3(e), 4 mks) — applied/contextual flavor of Shapley. **High signal:** rather than computing Shapley, explain a real-world application (data markets, federated learning).

4. **Pareto property in voting** (Q3(d), 5 mks) — first standalone "explain Pareto property" question (older years tested it as part of Borda/manipulation). **Defining Pareto property = easy points.**

**Theme:** AY2324 shifted toward **applied / conceptual sub-parts (5-6 marks each)** vs older verbatim formula questions. Expect more "explain why X applies to Y" framing in 2025.

---

## Section 7 — Topic gaps in existing study materials

### Past-paper topics MISSING / under-covered in 02-review-intel.md and 05-cheat-sheet.md (must add):

| Past-paper topic | Hits | Existing coverage | Gap action |
|---|---|---|---|
| **Decision network (3 node types + draw + EU compute)** | 4.5/5 | Mentioned in 05 back-side as Zhang Jie material; not given the heavy drill it deserves | **CRITICAL ADD: 25-30 marks/yr — biggest under-served topic.** Drill coffee-robot + flu-doctor templates fully |
| **Expected utility from utility table** | 4.5/5 | Light coverage in 05 | Add EU(Ag\|Env) formula + worked example for both decision-net and run-based formulations |
| **Agent Control Loop (5 steps verbatim)** | 2/5 | Brief mention | **ADD: 10 marks free if memorized verbatim.** Already verbatim repeated 2021→2024 |
| **Contract Net 5 stages + variants** | 2/5 + 2 sub-parts | Mentioned but not all 5 variants drilled | Add **leveled commitment + sub-contracting + main 5 stages + 1 application example (mask line / supply chain)** |
| **MAS application essay 8-9 reusable ideas** | 2.5/5 | Not really covered as essay-prep | **ADD reusable "8 key MAS ideas" list** for Q3(a) which is GUARANTEED |
| **MAS-objection rebuttal** ("isn't it just X?") | 1.5/5 | Not in cheat sheet | **ADD: distributed-systems rebuttal + social-science rebuttal** (verbatim repeat in 2024) |
| **Policy iteration numerical (full 2-step alg)** | 1.5/5 (heavy when present) | Light | **ADD: full worked policy iteration on 2-state MDP** since AY2122 had 19-mark question |
| **Third-price auction non-truthfulness counter-example** | 2/5 | Mentioned briefly | **ADD: concrete numerical counter-example with v=10, others (12,8)** |
| **"Social" property + 5 trends mapping** | 1.5/5 (verbatim 2x) | Not in cheat sheet | **ADD: 4-mark verbatim freebie** |
| **Bayes' theorem application in decision net** | 1/5 | Not really covered | Worth 12 marks if it returns; add Bayes formula + 1 worked example |

### Existing study topics that NEVER appear in past papers (deprioritize):

- **BDI architecture** — 0/5 hits despite syllabus presence.
- **AGENT0 / Agent-oriented programming** — 0/5.
- **Tileworld** — 0/5.
- **Subsumption / Brooks** — 0/5.
- **Deductive reasoning agent (formal logic)** — 0/5.
- **Value iteration** — 0/5 (only Policy Iteration appears!).
- **Prisoner's Dilemma cooperation recovery (program equilibria, mediators, shadow of future)** — 0/5 despite Bo An red-flagging.
- **Bo An's specific PD numbers** ((-1,-1)/(4,0)/(0,4)/(2,2)) — 0/5; Q4 always uses fresh matrices.

**Major contradiction with Bo An's red-text emphasis:** The review deck red-flags:
- "How to calculate Shapley" → Past papers test Shapley **conceptually only** (no full numerical 3-player computation in 5 years).
- "Cooperation recovery: program equilibria, mediators, shadow of the future" → Never appeared.
- "VCG" → Mentioned 1/5 (AY2223 sub-part on Vickrey + bundles).

**Interpretation:** Bo An's red-text is the **risk-cover** for things he **could** ask. Past papers favor: (a) Q4 matrix mechanics, (b) decision networks, (c) conceptual short-answers. Use the red-text as your "if it appears, you're ready" insurance, but allocate primary time to past-paper-frequent topics.

---

## Section 8 — Final empirical priority ranking

### TIER 1 — CERTAIN (≥4/5 papers OR appears every year in some form)

| Rank | Topic | Empirical | Marks/year |
|---|---|---|---|
| 1 | **Q4 Game theory matrix (DS / NE / Pareto / SW)** | 5/5 | 25 |
| 2 | **Decision network (3 nodes + draw + EU)** | 4.5/5 | ~25 (Q2 dominant) |
| 3 | **Expected utility numerical** | 4.5/5 | ~10-15 |
| 4 | **MAS application essay** (Q3(a)) | 2.5/5 (every year as Q3a) | 5-6 |
| 5 | **Auction truthfulness sub-part** | 2.5/5 (every year) | 5 |
| 6 | **Coalition / Shapley / Core sub-part** | 2.5/5 (every year) | 4-5 |
| 7 | **Voting (Plurality / Borda / Pareto / manipulation)** | 3/5 (sub-part each year) | 5-10 |

**Tier 1 total guaranteed marks: ~80-95 / 100.** Master these and you're at H2-H1 territory.

### TIER 2 — HIGH (2-3/5 papers, recently active)

| Rank | Topic | Empirical | Notes |
|---|---|---|---|
| 8 | **Contract Net (5 stages + variants)** | 4/5 | Missed in 2024 → likely back |
| 9 | **Agent Control Loop (5 steps)** | 2/5 (verbatim 2x) | 10-mk freebie if memorized |
| 10 | **MAS-objection rebuttal** | 1.5/5 (verbatim 2x) | "Isn't it just X?" pattern |
| 11 | **AI Agent / LLM-powered MAS** | 0.5/5 (NEW 2024) | 6-mk; high recency signal |
| 12 | **Env properties + "Social" + 5 trends** | 1.5/5 | Verbatim freebie |

### TIER 3 — POSSIBLE (heavy when present, or one-off)

| Rank | Topic | Empirical | Notes |
|---|---|---|---|
| 13 | **Policy iteration (full numerical)** | 1.5/5 | 19-mk in 2122; rotates with decision-net |
| 14 | **MDP discount factor** | 1/5 | Recent (2024) |
| 15 | **Bayes theorem in decision net** | 1/5 | 12-mk in 2223 |
| 16 | **Reactive agent formal (see/action)** | 1/5 | |
| 17 | **Agent runs formalism** | 1/5 | 12-mk in 2122 |

### TIER 4 — IGNORE (0/5 hits)

BDI, AGENT0, Tileworld, Subsumption, Deductive reasoning, value iteration, PD-cooperation-recovery, multi-agent learning theory.

---

## Section 9 — 5 specific drill questions (highest exam-yield)

### Drill 1 — AY2324 Q4 (game theory matrix, 25 marks) — HIGHEST YIELD

Two 2×2 matrices:
- Matrix 1: A:up (-2,-1)/(2,0); A:down (-1,0)/(1,-1)
- Matrix 2: A:up (0,-2)/(-1,0); A:down (-2,1)/(0,-1)

**Answer skeleton (Matrix 1):**
- DS: Neither A nor B has DS (A: down beats up at left, up beats down at right; B: similar).
- NE: Check 4 cells. (up,right)=(2,0): A: 2>1 stay; B: 0>-1 stay → NE. (down,left)=(-1,0): A: -1>-2 stay; B: 0>-1 stay → NE. **Two NEs.**
- Pareto: (up,right)=(2,0) is PO (no cell strongly dominates). (down,left)=(-1,0) is **not** PO (dominated by (2,0)). Others: (-2,-1) dominated; (1,-1) dominated by (2,0). **Only (up,right).**
- SW: 2 (winner: up,right).

**Skeleton (Matrix 2):**
- DS: A: up: max(0,-1); down: max(-2,0). Compare row-wise: at left: 0 > -2 → up better; at right: -1 < 0 → down better. **No DS A.** B: at A=up: -2 vs 0 → right better; at A=down: 1 vs -1 → left better. **No DS B.**
- NE: (up,left)=(0,-2): A: 0 vs -2 stay; B: -2 vs 0 → deviate. Not NE. (up,right)=(-1,0): A: -1 vs 0 → deviate. Not NE. (down,left)=(-2,1): A: -2 vs 0 → deviate. Not NE. (down,right)=(0,-1): A: 0 vs -1 stay; B: -1 vs 1 → deviate. Not NE. **No pure NE.**
- Pareto: (0,-2): not dominated → PO. (-1,0): not dominated → PO. (-2,1): not dominated → PO. (0,-1): (0,-1) vs (0,-2) → (0,-1) ≥ (0,-2) weakly dominates → (0,-2) NOT PO. Recheck: (0,-1) dominates (0,-2)? Same A=0, B: -1 > -2 ✓ weakly. So **(0,-2) NOT PO.** (-1,0), (-2,1), (0,-1) are PO.
- SW: 0+(-2)=-2; -1+0=-1; -2+1=-1; 0+(-1)=-1. Max = -1, achieved by (up,right), (down,left), (down,right). **Three-way tie.**

### Drill 2 — AY2324 Q2 (coffee robot decision network, 25 marks)

Already worked in §4.2: **EU(Yes)=-10, EU(No)=0 → don't get coffee.**

Sub-question (b): If drops & cleans: -120; doesn't clean: -100 → **don't clean** if dropped. If didn't drop & cleans: -30; doesn't: 80 → **don't clean.** If didn't get coffee & cleans: -20; doesn't: 0 → **don't clean.**

### Drill 3 — AY2122 Q2 (policy iteration on 2-state MDP, 25 marks)

Setup: 2 states {S, S'}, R(S)=3, R(S')=2, actions {a=noop, b=flip}, γ=0.5. Initial policy: a in both states.

**Step 1 — Policy evaluation under π₀ = (a in S, a in S'):**
- V(S) = R(S) + γ·V(S) = 3 + 0.5·V(S) → 0.5·V(S) = 3 → V(S) = 6.
- V(S') = R(S') + γ·V(S') = 2 + 0.5·V(S') → V(S') = 4.

**Step 2 — Policy improvement:**
- At S: Q(S, a) = 3 + 0.5·6 = 6. Q(S, b) = 3 + 0.5·V(S') = 3 + 0.5·4 = 5. Best = a. (No change.)
- At S': Q(S', a) = 2 + 0.5·4 = 4. Q(S', b) = 2 + 0.5·V(S) = 2 + 0.5·6 = 5. Best = **b** (change!).

New policy π₁ = (a in S, b in S').

**Step 3 — Re-evaluate under π₁:**
- V(S) = 3 + 0.5·V(S) → V(S) = 6 (unchanged).
- V(S') = 2 + 0.5·V(S) = 2 + 3 = 5.

**Step 4 — Improve:**
- At S: Q(S,a) = 3 + 0.5·6 = 6. Q(S,b) = 3 + 0.5·5 = 5.5. Best = a (no change).
- At S': Q(S',a) = 2 + 0.5·5 = 4.5. Q(S',b) = 2 + 0.5·6 = 5. Best = b (no change).

**Converged. Optimal policy: a in S, b in S'. V*(S)=6, V*(S')=5.**

### Drill 4 — AY2324 Q3(c) third-price auction (5 marks)

**Question:** "Consider a third-price auction where the winner is the bidder who submits the highest bid, but he/she only pays the third highest bid. Is the third-price auction truthful? Explain why."

**Answer (concise, full marks):** No, third-price auctions are NOT truthful. Counter-example: Suppose your true value v = 10, and other agents bid 12 and 8.
- Truthful bid (b=10): you lose (12 wins). Utility = 0.
- Strategic bid (b=13): you win, pay third-highest (=8). Utility = 10−8 = **2 > 0**.

So overbidding strictly improves your payoff in some cases. Truth-telling is **not a dominant strategy**. Intuition: in third-price, the winner pays less than the second price, so there's incentive to bid above your value to secure the win — the price you pay is decoupled from the bid that just-loses to you.

### Drill 5 — AY2324 Q3(a) LLM-powered MAS (6 marks)

**Question:** "Building agents with LLM is now a very hot area in AI… List and briefly explain at least three key ideas we discussed in the course which can be used to build a successful LLM-powered multi-agent system."

**Answer skeleton (pick 3-4 from):**
1. **Communication** — agents need shared protocol/language. LLM-MAS: natural language as ACL; structured tool-calling protocols (e.g., function-calling JSON) ensure interoperability.
2. **Cooperation / coordination via Contract Net** — task allocation among LLM agents. A "manager" LLM decomposes a task and broadcasts; "contractor" LLMs bid based on their tool capabilities; awarded tasks executed independently. Enables hierarchical decomposition.
3. **Role specialization (heterogeneous agents)** — different LLM agents instantiated with different system prompts (planner / executor / critic / memory-keeper). Mirrors deliberative+reactive split.
4. **Game-theoretic mechanism design** — when LLM agents represent self-interested principals (e.g., negotiation bots), use truthful mechanisms (Vickrey) to ensure no agent gains by manipulating its inputs.
5. **Voting / consensus** — when LLM agents disagree (debate framework, multi-agent reasoning), aggregate via Borda or pairwise majority to reduce hallucination.
6. **Memory + belief revision** — persistent state across turns mirrors classical agent BRF (belief revision function) → ensures rationality across long-horizon tasks.

---

## Section 10 — Time-allocated study plan (revised, 17 hours)

### Old proposed split (from prior agents): 35/25/20/10/5/5

### New empirical split:

| Hours | % | Topic | Justification |
|---|---|---|---|
| **3.5h** | **20.6%** | **Q4 game theory drills** (DS/NE/Pareto/SW on 6+ matrices) | 5/5 hits, 25 mks GUARANTEED. Drill all 5 past matrices + Bo An's PD. |
| **3.0h** | **17.6%** | **Decision network + EU computations** | 4.5/5 hits, ~25 mks. Drill coffee-robot (1819+2324), flat A/B (2021), flu (2223). |
| **2.0h** | **11.8%** | **Coalitions + auctions + voting sub-parts** | 7-8 marks/year combined; verbatim third-price already pinned for 2025. |
| **1.5h** | **8.8%** | **MAS application essay (Q3a) reusable list** | Drill an 8-bullet generic list adaptable to any current-year app. |
| **1.5h** | **8.8%** | **Contract Net + Agent Control Loop verbatim** | CN missed 2024 (overdue); ACL 10-mk verbatim freebie. |
| **1.5h** | **8.8%** | **Policy iteration full numerical** | 19-mk in 2122; due back if MDP cycle returns. Use my § 9 Drill 3. |
| **1.0h** | **5.9%** | **MAS-objection rebuttals + "Social"+5 trends + agents-vs-objects** | Recurring 4-6 mk freebies. Memorize verbatim. |
| **1.0h** | **5.9%** | **AI Agent / LLM-powered MAS prep** | NEW 2024; high recency signal; 6-mk. |
| **1.0h** | **5.9%** | **Bayes' theorem in decision net + MDP discount factor** | Last-cycle questions; med risk. |
| **1.0h** | **5.9%** | **Reactive agent + agent runs + bounded-optimal one-offs** | Watch-list buffer. |
| **0.0h** | **0%** | **BDI / AGENT0 / Tileworld / Subsumption / Deductive / Value Iteration / PD-recovery** | 0/5 hits. **SKIP.** |

**Total: 17h.** Tier-1 alone covers ~80 marks of expected exam content. Tier-2 covers another ~15. **Tier 3 + 4 = optional buffer for surprise.**

### Concrete schedule (assuming exam tomorrow 17:00):

| Block | Hours | Activity |
|---|---|---|
| Tonight 7-9pm | 2h | Drill Q4 matrices (all 5 papers) |
| Tonight 9-11pm | 2h | Drill decision network (coffee + flat + flu) |
| Tonight 11-12 | 1h | Memorize Agent Control Loop + Social/5-trends + objection rebuttals + agents-vs-objects |
| Sleep ≥ 6h | — | Non-negotiable |
| Morning 7-9 | 2h | Coalitions + Shapley conceptual + auctions truthfulness (3 types + VCG) |
| Morning 9-10 | 1h | Policy iteration numerical drill |
| Morning 10-11 | 1h | Voting (Plurality/Borda/Pareto/manipulation) |
| Morning 11-12 | 1h | Contract Net 5 stages + variants + MAS-application essay 8 ideas |
| Lunch 12-1 | 1h | Light review + AI Agent/LLM prep (NEW 2024) |
| Afternoon 1-2 | 1h | Bayes + MDP discount factor + reactive agent buffer |
| Afternoon 2-3 | 1h | Build A4 cheat sheet (mental, since closed-book) — verbatim recall test |
| Afternoon 3-4 | 1h | Final pass on weakest drill + last 2024 paper full-mock |
| Afternoon 4-5 | — | Travel, calm, hydrate |
| 5pm | — | EXAM |

---

## REPORT BACK

**(a) Single most-frequent topic (highest empirical priority):**
**Q4 Game theory matrix (DS / NE / Pareto / Social Welfare).** Appears 5/5 papers, identical 4-part structure, identical mark split (5/8/7/5 = 25), guaranteed Q4. This is **25 free marks** if you drill DS/NE/Pareto/SW mechanics on 5+ matrices.

**(b) Biggest gap between existing study materials and past-paper evidence:**
**Decision network + expected utility numerical computation is heavily under-represented in 02-review-intel and 05-cheat-sheet** despite being 4.5/5 hits worth ~25 marks/year. The existing materials over-index on Bo An's red-flagged Shapley/auction/voting (correctly identified as Tier 1) but under-cover the **Zhang-Jie-half decision-network drill which is mathematically guaranteed** in the past papers. Specifically, the **coffee-robot template was reused VERBATIM in 1819 and 2324 with only the drop-probability and utility numbers changed** — the highest-yield single drill in the entire 5-year corpus, and it's barely mentioned in the existing cheat sheet.

**(c) Single most surprising finding:**
**Bo An red-flags "How to calculate Shapley" in the review deck, but a full numerical Shapley computation has NEVER appeared in 5 years of past papers.** Shapley appears 5/5 years, but always conceptually (define core / explain difference / apply to data pricing) — 4-5 marks. Meanwhile, **Policy Iteration appeared at 19 marks in AY2122 as a full numerical, despite Bo An flagging the Agentic-RL deck as "[Not covered in exam]"** — meaning classical-MDP policy-iteration IS in scope and very heavy when present. Net implication: prioritize Policy Iteration drill over Shapley-calculation drill, contradicting the prior 02-review-intel.md confidence ranking.

**Bonus surprise:** Q4 has used Bo An's PD numbers (-1,-1)/(4,0)/(0,4)/(2,2) ZERO times in 5 years — he uses fresh matrices each year. Don't waste memory on those numbers; memorize the method.

**(d) Word count:** ~5,200 words.
