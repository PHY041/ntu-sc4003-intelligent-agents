---
title: "SC4003 Pack 01 — Verbatim Repeats (Memorize Word-for-Word)"
subtitle: "10 highest-confidence answers from 5-year past-paper analysis"
geometry: margin=0.7in
fontsize: 11pt
mainfont: "Helvetica"
monofont: "Menlo"
header-includes:
  - \usepackage{xcolor}
  - \usepackage{fancyhdr}
  - \pagestyle{fancy}
  - \fancyhead[L]{SC4003 Pack 01 — Verbatim Repeats}
  - \fancyhead[R]{\thepage}
---

# Why this pack first

These are answers that have **already repeated verbatim or near-verbatim** across multiple past-paper years. Highest probability of recurrence in AY2425.

**Total expected marks: ~40-50** if all 10 appear (estimate 5-7 will recur).

**Study time: 30-45 minutes.** Read → hand-copy once → close book → quiz yourself → redo errors.

---

# 1. Agent Control Loop — 5 Steps (10 marks)

**History:** AY2021 Q1(c) → AY2324 Q1(a). **Verbatim repeat across 3-year gap.**

**Q (verbatim):** "Clearly list the 5 steps of the Agent Control Loop."

**Answer (memorize):**

1. **Observe the world** — perceive environment via `see(e) → percept`
2. **Update internal state** — belief revision: `B := brf(B, percept)`
3. **Generate options** — deliberation: `D := options(B, I)`
4. **Filter intentions** — `I := filter(B, D, I)`
5. **Plan & execute** — `π := plan(B, I)`; then `execute(π)`

**Marking hint:** all 5 names + the function notation = 10 marks.

---

# 2. Third-Price Auction Truthfulness (5 marks)

**History:** AY2021 Q3(c) → AY2324 Q3(c). **Verbatim repeat.**

**Q (verbatim):** "Consider a third-price auction where the winner is the bidder who submits the highest bid, but he/she only pays the third highest bid. Is the third-price auction truthful? Explain why."

**Answer:**

**No, the third-price auction is NOT truthful** (truth-telling is not a dominant strategy).

**Counter-example:** Suppose your true value `v = 10`, and other agents bid `12` and `8`.

| Strategy | Outcome | Utility |
|----------|---------|---------|
| Truthful (b=10) | You lose (12 wins) | 0 |
| Strategic (b=13) | You win, pay 3rd-highest = 8 | 10 − 8 = **2 > 0** |

So overbidding **strictly improves payoff** in cases where the highest competing bid is just above your value. **The price you pay (3rd-highest) is decoupled from the bid that just beats yours**, breaking the truth-telling incentive.

∴ Truth-telling is not a dominant strategy.

---

# 3. "Social" Property + 5 Trends (4 marks)

**History:** AY1819 Q1(b) → AY2324 Q1(c). **Near-verbatim repeat.**

**Q (verbatim):** "One of the properties that an intelligent agent needs to have is 'social'. What does this property mean? Which of the five trends in the history of computing has made this property possible?"

**Answer:**

- **Social property** = the ability of an agent to interact with other agents (and possibly humans) via an **agent-communication language** to **cooperate, coordinate, and negotiate**.

- **Enabling trend: Interconnection** (computers becoming ubiquitously networked, allowing agents to find and communicate with each other).

- **All 5 trends (memorize):** Ubiquity · **Interconnection** · Intelligence · Delegation · Human-orientation.

---

# 4. Core vs Shapley Value Difference (5 marks)

**History:** AY1819 Q3(d) → AY2223 Q3(d). **Verbatim repeat after 4-year gap.**

**Q (verbatim):** "What is the difference between the core and the Shapley value?"

**Answer (table is fastest):**

| Aspect | Core | Shapley value |
|--------|------|---------------|
| Concept | **Stability** | **Fairness** |
| Type | A SET of payoff vectors | A SINGLE payoff vector |
| Conditions | (a) Σxᵢ = v(N) ; (b) ∀S ⊆ N: Σᵢ∈S xᵢ ≥ v(S) | φᵢ = Σ_{S⊆N\{i}} [|S|!(n−|S|−1)!/n!] · [v(S∪{i}) − v(S)] |
| Existence | May be **EMPTY** | Always **EXISTS, UNIQUE** |
| Interpretation | No coalition can profitably defect | Average marginal contribution over all orderings |

**Key:** Core = "no group wants to break away"; Shapley = "each player paid by average marginal contribution". Shapley is not always in the core; the core may be empty even when Shapley is well-defined.

---

# 5. MAS Objection — "Isn't It Just Distributed Systems?" (4-6 marks)

**History:** AY1819 Q1(a). **Pattern recurs in 3/5 papers** (with social-science variant).

**Q template:** "Isn't a multi-agent system just a distributed/concurrent system? Provide arguments against this objection."

**Answer (3 strong arguments):**

1. **MAS agents are autonomous** — they decide independently whether to perform an action on request; distributed systems assume cooperation by design.

2. **MAS agents are self-interested** — they may have conflicting goals; distributed systems share a common goal.

3. **MAS focuses on negotiation, encounters, and incentive design** for self-interested agents (Contract Net, auctions, mechanism design); distributed systems focus on resource sharing and synchronization.

---

# 6. MAS Objection — "Isn't It Just Social Science?" (4 marks)

**History:** AY2021 Q1(a) → AY2324 Q1(d). **Verbatim repeat.**

**Q (verbatim):** "The question 'Isn't it all just Social Science?' is an objection to the multi-agent system field. Provide arguments against this objection."

**Answer (3 strong arguments):**

1. **MAS focuses on engineering computational systems** with concrete protocols (Contract Net, auctions, Shapley value); social science describes human behavior, MAS designs system behavior.

2. **MAS deals with algorithmic complexity** — e.g., NP-hardness of voting manipulation, complexity of coalition formation. Social science doesn't engage with computational complexity.

3. **Cross-fertilization, not subsumption** — artificial societies need not mirror human ones. We design protocols for AI-AI or AI-human interaction with formal guarantees.

---

# 7. Coffee-Robot Decision Network — 3-Part Template (25 marks total: 10/6/9)

**History:** AY1819 Q2 → AY2324 Q2. **Identical 3-sub-question structure**, only utility numbers and drop probability change.

**Q template:** Given utility table for decisions `{get_coffee Y/N}` and `{clean_up Y/N}` with conditional drop probability `p`:

- **(a) [10 mks]** Three node types in decision network + draw network.
- **(b) [6 mks]** Should clean up if dropped / didn't drop / didn't get coffee?
- **(c) [9 mks]** Should agent get coffee? Show all calculation steps.

**Answer template:**

**(a) Three node types:**

1. **Chance node** (oval/circle) — random variable with conditional probability table (e.g., `drop`).
2. **Decision node** (rectangle) — agent's choice/action (e.g., `get_coffee`, `clean_up`).
3. **Utility node** (diamond) — utility as a function of parents.

**Network structure:** `get_coffee` → `drop` (chance) → `clean_up` (decision); arrows from `get_coffee`, `drop`, `clean_up` → `Utility`.

**(b)** For each scenario, compare the 2 relevant utility entries directly; pick max.

**(c)** EU(get_coffee = Yes):
- For each `drop` outcome (Y/N), pick max utility over `clean_up` decision
- EU(Yes) = P(drop) · max(U|drop) + P(no_drop) · max(U|no_drop)

EU(get_coffee = No) is the simple expected utility under "no coffee, no drop possible" branch.

Pick max of EU(Yes) vs EU(No).

**Sanity check:** if EU(No) ≥ 0 ≥ EU(Yes), don't get coffee. AY2324 case: EU(Yes)=−10, EU(No)=0 → don't get coffee.

---

# 8. Vickrey Truthfulness Proof (5 marks)

**History:** AY2122 Q3(c). High likelihood of return.

**Q (verbatim):** "Why is the Vickrey (second-price sealed-bid) auction truthful?"

**Answer (case analysis on bid b vs true value v):**

Bidding `b = v` is a **weakly dominant strategy**.

- **Case b > v (overbid):** If you'd already win at b=v, no change. If you newly win because of overbid AND the 2nd-highest is > v, you pay > v → utility < 0 (losing money). Truthful bid would have given utility = 0. **Strictly worse.**

- **Case b < v (underbid):** If you'd already lose at b=v, no change. If you newly lose because of underbid AND the 2nd-highest is in `[b, v)`, you forgo positive utility (= v − 2nd-highest > 0). **Strictly worse.**

- **Case b = v:** Always at least as good as any other bid; sometimes strictly better.

∴ b = v weakly dominates → truth-telling is a (weakly) dominant strategy.

---

# 9. Plurality vs Borda + Pareto Property (5 marks)

**History:** AY2223 Q3(e); AY2324 Q3(b)+(d). Combined likelihood very high.

**Plurality:** each voter votes for top candidate; candidate with most votes wins.

**Borda count (m candidates):** rank-i gets (m−i) points (1st = m−1, 2nd = m−2, …, last = 0). Sum across voters; max wins.

**Pareto property (voting):** if **every** voter prefers A to B, then social ranking has A > B.

- Plurality **satisfies** Pareto.
- Borda **satisfies** Pareto.
- Both can fail **Independence of Irrelevant Alternatives (IIA)** — Arrow's impossibility theorem.

**Manipulation (tactical voting):**

- **Plurality:** if your top can't win, switch your reported top vote to your 2nd preference to block your worst outcome.
- **Borda:** "burying" — rank a strong rival last to drop their score, even if not your true preference.

---

# 10. Contract Net — 5 Stages + Variants (5-10 marks)

**History:** 4/5 papers (missing AY2324 → due back).

**5 stages (memorize):**

1. **Recognition** — agent recognizes a task it cannot (or doesn't want to) perform alone.
2. **Announcement** — manager broadcasts task announcement (eligibility, task, bid spec, expiration).
3. **Bidding** — potential contractors evaluate, submit bids.
4. **Awarding** — manager evaluates bids, awards contract to best bidder.
5. **Expediting** — chosen contractor performs task, returns results.

**Two variants (drill these):**

- **Sub-contracting:** awarded contractor itself becomes a manager, decomposes received task, broadcasts sub-tasks. *Benefit:* hierarchical decomposition; recursive problem-solving; scalability.

- **Leveled commitment:** contracts breakable for a penalty. *Benefit:* handles dynamic environments; exploits new high-value opportunities; total welfare can improve even with penalties paid.

**Application example** (drill on these): mask production line / disrupted supply chain / hospital robot allocation / multi-LLM agent task decomposition.

---

# Recall checklist (test yourself once you've read)

Tick when you can recite from memory **without notes**:

- [ ] 1. Agent Control Loop 5 steps
- [ ] 2. Third-price counter-example with v=10, others (12, 8)
- [ ] 3. Social property + Interconnection trend
- [ ] 4. Core vs Shapley table
- [ ] 5. Distributed-systems rebuttal (3 args)
- [ ] 6. Social-science rebuttal (3 args)
- [ ] 7. Coffee-robot 3-part Q structure
- [ ] 8. Vickrey 3-case proof (b > v / b < v / b = v)
- [ ] 9. Plurality + Borda + Pareto + 2 manipulation patterns
- [ ] 10. Contract Net 5 stages + 2 variants

If you can recite all 10 from memory, **you've banked ~40-50 marks before walking in**.
