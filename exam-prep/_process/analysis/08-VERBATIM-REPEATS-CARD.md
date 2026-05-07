# SC4003 — Top 10 Verbatim Repeat Candidates (Memorize Word-for-Word)

**Source:** 5-year past paper analysis (`06-past-paper-analysis.md`) — these are questions that have ALREADY repeated verbatim or near-verbatim across years. Highest probability of recurrence in AY2425 paper.

---

## #1 — Agent Control Loop 5 Steps (10 marks)
**History:** AY2021 Q1(c) → AY2324 Q1(a). Verbatim repeat.

**Q:** "Clearly list the 5 steps of the Agent Control Loop."

**A:**
1. **Observe the world** — perceive environment via `see(e) → percept`
2. **Update internal state** — belief revision function: `B := brf(B, percept)`
3. **Generate options** — `D := options(B, I)` (deliberation)
4. **Filter** — commit to intentions: `I := filter(B, D, I)`
5. **Plan & execute** — `π := plan(B, I)`; `execute(π)`

---

## #2 — Third-price auction non-truthfulness (5 marks)
**History:** AY2021 Q3(c) → AY2324 Q3(c). Verbatim repeat.

**Q:** "Consider a third-price auction where the winner is the bidder who submits the highest bid, but he/she only pays the third highest bid. Is the third-price auction truthful? Explain why."

**A:** **No, third-price auctions are NOT truthful (truth-telling is not a dominant strategy).**

**Counter-example:** Suppose your true value v=10, and other agents bid 12 and 8.
- Truthful bid (b=10): You lose because 12 > 10. Utility = 0.
- Strategic bid (b=13): You win, pay 3rd-highest = 8. Utility = 10 − 8 = **2 > 0**.

So overbidding strictly improves your payoff when you would otherwise lose to a competitor whose bid is just above your value. The price you pay (3rd-highest) is decoupled from the bid that just-loses to you, breaking the truth-telling incentive. **∴ Truth-telling is not a dominant strategy.**

---

## #3 — "Social" property + 5 trends (4-6 marks)
**History:** AY1819 Q1(b) → AY2324 Q1(c). Near-verbatim repeat.

**Q:** "One of the properties an intelligent agent needs is 'social'. What does this property mean? Which of the 5 trends in computing made it possible?"

**A:**
- **Social** = the ability of an agent to interact with other agents (and possibly humans) via agent-communication language to **cooperate, coordinate, and negotiate**.
- **Enabling trend:** **Interconnection** (computers becoming ubiquitously networked, allowing agents to find and communicate with each other). **Ubiquity** also contributes (everywhere computing creates the substrate for many agents to coexist).
- **All 5 trends:** Ubiquity, **Interconnection**, Intelligence, Delegation, Human-orientation.

---

## #4 — Coffee-robot decision network (25 marks total — 10/6/9)
**History:** AY1819 Q2 → AY2324 Q2. Verbatim 3-part structure with different numbers.

**Q template:** Robot (or person) decides whether to get coffee. Probability p of dropping coffee. After dropping, option to clean up. Utility table given.

**Sub-questions ALWAYS:**
- (a) 3 node types + draw decision network (10 marks)
- (b) Should clean up if dropped / didn't drop / didn't get coffee? (6 marks)
- (c) Should get coffee? Show steps. (9 marks)

**Method:**
- (a) Three node types:
  1. **Chance node** (oval/circle) — random variable with conditional probability table.
  2. **Decision node** (rectangle) — agent's choice/action.
  3. **Utility node** (diamond) — utility as function of parents.
  Draw arrows from `get_coffee → drop`, `get_coffee → clean_up`, `drop → clean_up`, all → utility.

- (b) For each scenario, just compare the 2 relevant utility entries directly.

- (c) EU(Yes) using nested optimal clean-up:
  - For each "drop" outcome, pick max utility over clean-up choice.
  - Sum: P(drop) × max_clean_up(U|drop) + P(no drop) × max_clean_up(U|no drop)
  - Compare to EU(No) (only one outcome path, no drop possible).

---

## #5 — "Difference between core and Shapley value" (5 marks)
**History:** AY1819 Q3(d) → AY2223 Q3(d). Verbatim repeat.

**Q:** "What is the difference between the core and the Shapley value?"

**A:**
| | Core | Shapley value |
|---|---|---|
| **Concept** | Stability | Fairness |
| **What it is** | A SET of payoff vectors | A SINGLE payoff vector |
| **Conditions** | Σxᵢ = v(N) AND ∀S ⊆ N: Σᵢ∈S xᵢ ≥ v(S) | φᵢ = Σ_{S⊆N\{i}} [|S|!(n−|S|−1)!/n!] · [v(S∪{i}) − v(S)] |
| **Existence** | May be EMPTY | Always EXISTS, always UNIQUE |
| **Interpretation** | No coalition wants to defect | Each agent gets average marginal contribution over all orderings |

The core captures **stability** (no group can profitably break away); the Shapley value captures **fairness** (each player receives a payoff proportional to their average marginal contribution). The Shapley value is not always in the core; the core may be empty even when Shapley is well-defined.

---

## #6 — MAS-objection rebuttal "Isn't it just X?" (4-6 marks)
**History:** AY1819 Q1(a, distributed) → AY2021 Q1(a, social science) → AY2324 Q1(d, social science). 3 of 5 papers.

**Most-likely 2425 framing:** "Isn't multi-agent systems just distributed systems?" OR "Isn't it just social science?"

**Distributed-systems rebuttal (memorize):**
1. MAS agents are **autonomous** — they decide independently whether to cooperate; distributed systems assume cooperation by design.
2. MAS agents are **self-interested** — they may have conflicting goals; distributed systems share a common goal.
3. MAS focuses on **negotiation, encounters, and incentive design** for self-interested agents; distributed systems focus on resource sharing and synchronization.

**Social-science rebuttal:**
1. MAS focuses on **engineering computational systems** (concrete protocols like Contract Net, auctions, Shapley value) rather than just describing human behavior.
2. MAS deals with **algorithmic and computational complexity** (e.g., NP-hardness of voting manipulation, complexity of coalition formation) — social science doesn't.
3. **Cross-fertilization, not subsumption** — artificial societies need not mirror human ones; we design protocols for AI-AI or AI-human interaction with formal guarantees.

---

## #7 — Q4 game-theory method (25 marks GUARANTEED)
**History:** 5/5 papers, identical sub-part structure (5/8/7/5).

### Sub-part structure:
- **(a) Dominant strategy (5 marks):** For each player, check if one strategy weakly dominates all others (i.e., gives ≥ payoff in every column for row player). State explicitly: "DS for A is X because for every column j, payoff(X, j) ≥ payoff(Y, j) for all Y."
- **(b) Nash equilibrium (8 marks):** For each cell, check if each player would unilaterally deviate. Cell (s_A, s_B) is NE iff no Y_A: payoff(Y_A, s_B) > payoff(s_A, s_B) AND no Y_B: payoff(s_A, Y_B) > payoff(s_A, s_B). **Show the comparison for each cell explicitly.**
- **(c) Pareto optimal (7 marks):** Cell is PO iff no other cell weakly dominates it (i.e., gives ≥ to both AND > to at least one). Pair-compare every cell against every other.
- **(d) Social welfare (5 marks):** Sum payoffs in each cell. Pick max(s).

### Common pitfalls
- NE: forgetting to check BOTH players (must verify neither wants to deviate)
- Pareto: confusing weak vs strict dominance (weak with strict-on-one-coord is enough to dominate)
- Multiple NEs / multiple Pareto outcomes are NORMAL — list all.

---

## #8 — Vickrey truthfulness proof (5 marks)
**History:** AY2122 Q3(c). Likely returns; complement to 3rd-price.

**Q:** "Why is the Vickrey (second-price sealed-bid) auction truthful?"

**A:** Bidding the true value v is a **weakly dominant strategy** for each bidder. Case analysis on bid b vs true value v:

- **Case b > v (overbidding):**
  - If b is still not the highest, no change vs truthful.
  - If b becomes the highest but the 2nd-highest bid > v, you win and pay > v → utility < 0. Truthful bid would have lost (utility = 0). **Strictly worse.**
  - Otherwise no change.

- **Case b < v (underbidding):**
  - If you would have won with b=v but lose with b<v (i.e., 2nd-highest is between b and v), you forgo positive utility (v − 2nd-highest > 0). **Strictly worse.**
  - Otherwise no change.

- **Case b = v (truthful):** Never strictly worse than the alternatives. Always at least as good.

∴ b = v weakly dominates all other bids. Truth-telling is a (weakly) dominant strategy.

---

## #9 — Plurality vs Borda + Pareto property (5 marks)
**History:** AY2223 Q3(e), AY2324 Q3(b)+(d). Will likely combine in 2425.

**Plurality:** each voter votes for top candidate; most votes wins.
**Borda count (m candidates):** rank-i gets (m−i) points (1st = m−1, 2nd = m−2, …, last = 0). Sum across voters; max wins.

**Pareto property (voting):** if every voter prefers A to B, then the social ranking has A above B.
- Plurality: **satisfies Pareto.**
- Borda: **satisfies Pareto.**
- Both can fail Independence of Irrelevant Alternatives (IIA) — Arrow's impossibility.

**Manipulation (tactical voting):** voter misrepresents true preferences to obtain a better outcome.
- **Plurality manipulation:** if your top can't win, switch your reported top vote to your 2nd preference to block your worst outcome.
- **Borda manipulation:** "burying" — rank a strong rival last to drop their score, even if not your true preference.

---

## #10 — Contract Net 5 stages + variant (5-10 marks)
**History:** 4/5 papers, missing in AY2324 → due back.

**5 stages (memorize):**
1. **Recognition** — agent recognizes a task it can't (or doesn't want to) perform alone.
2. **Announcement** — manager broadcasts task announcement (eligibility specs, task description, expiration time, bid format).
3. **Bidding** — potential contractors evaluate the announcement and submit bids (or none).
4. **Awarding** — manager evaluates bids and awards contract to best bidder.
5. **Expediting** — chosen contractor performs the task and reports results.

**Variants:**
- **Sub-contracting:** awarded contractor itself becomes a manager, decomposes its received task, broadcasts sub-tasks. Benefit: hierarchical decomposition, recursive problem-solving, scalability.
- **Leveled commitment:** contracts are breakable for a penalty. Benefit: handles dynamic environments, exploits new high-value opportunities; total welfare can improve even after both parties pay penalties.

**Application example (drill on these): mask production line / disrupted supply chain / hospital robot allocation / multi-LLM agent task decomposition.**

---

## Quick-recall checklist (review 3× tonight, 3× tomorrow morning)

- [ ] Agent Control Loop 5 steps (verbatim)
- [ ] 3rd-price counter-example with v=10, others (12, 8)
- [ ] "Social" + Interconnection trend
- [ ] Coffee-robot 3 sub-question template
- [ ] Core vs Shapley table
- [ ] MAS objection rebuttals (distributed-systems + social-science)
- [ ] Q4 method: DS / NE / Pareto / SW (write the recipe in your head before each Q4 attempt)
- [ ] Vickrey 3-case truthfulness proof
- [ ] Plurality vs Borda + Pareto property + 2 manipulation patterns
- [ ] Contract Net 5 stages + 2 variants

If you can recite all 10 from memory, you've banked ~50-70 marks before walking in.
