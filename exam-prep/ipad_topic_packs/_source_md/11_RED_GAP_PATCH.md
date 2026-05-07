---
title: "SC4003 Pack 11 — RED Gap Patch (Coverage Audit Result)"
subtitle: "9 small cards closing the only RED gaps not in Packs 01-10"
geometry: margin=0.7in
fontsize: 11pt
mainfont: "Helvetica"
header-includes:
  - \usepackage{fancyhdr}
  - \pagestyle{fancy}
  - \fancyhead[L]{SC4003 Pack 11 — RED Gap Patch}
  - \fancyhead[R]{\thepage}
---

# Why this pack exists

A coverage audit cross-checked all RED items in Bo An's `MAS Review.pdf` against the 11 iPad packs. Found **1 critical gap + 8 partial gaps**. This pack closes them.

Total study time: **~15 minutes.** Read once, recite once.

---

# 🔴 CRITICAL — must memorize (the only ✗ gap)

## 1. PD Cooperation Recovery (Bo An's RED, but past papers never tested it)

**Bo An's review explicitly RED-flags 3 names. Memorize them — even if past papers never asked, this is the one item where Bo An's emphasis exceeds empirical evidence.**

If a question asks: *"How can cooperation be recovered in the Prisoner's Dilemma?"*, list these 3:

1. **Program Equilibria** — agents commit in advance to a publicly-visible program (e.g., source code) that conditions cooperation on the other agent's program. By tying their own behavior to the other's, agents can credibly enforce cooperation that wouldn't be a Nash equilibrium under one-shot play.

2. **Mediators** — a trusted third party that observes agents' actions and enforces sanctions on defectors (or rewards on cooperators). Transforms a non-cooperative game into one where defection is no longer rational.

3. **Shadow of the Future** (Iterated PD / Folk Theorem) — when the game is repeated indefinitely (or with high enough continuation probability), strategies like Tit-for-Tat sustain cooperation as a (subgame-perfect) equilibrium. Future retaliation deters present defection.

**1-line summary:** Cooperation can be recovered via (a) credible commitment (program equilibria), (b) third-party enforcement (mediators), or (c) repeated interaction (shadow of the future / Folk Theorem).

---

# ⚠ PARTIAL — strengthen (8 small cards)

## 2. MAS Definition (1-line card)

**Multi-agent system** = "A system composed of multiple interacting intelligent agents, where each agent acts on behalf of users with different goals and motivations, and where agents must be able to **cooperate, coordinate, and negotiate** with one another."

(Bo An red-flags both "Definition of MAS" and "Interaction (cooperate, coordinate, negotiate)" — the second phrase is the key clause.)

---

## 3. Bo An's Specific PD Matrix (back-pocket — past papers never use, but might)

```
              j: defect    j: cooperate
i: defect    (-1, -1)      (4, 0)
i: cooperate (0, 4)        (2, 2)
```

**Note:** this matrix is unusual — verify each calc manually if asked. Standard analysis (using Q4 Pack 02 method):

- For i: at j=defect: -1 (i defect) vs 0 (i cooperate) → **cooperate better**. At j=cooperate: 4 (i defect) vs 2 (i cooperate) → **defect better**. **No DS for i.**
- For j: by symmetry, **no DS**.
- NE: check 4 cells. (Defect, Defect)=(-1,-1): i wants cooperate (0>-1), deviate. NOT NE. (Defect, Cooperate)=(4,0): i: 4>2 stay; j: 0<4 deviate. NOT NE. (Cooperate, Defect)=(0,4): i: 0<-1? no, 0 > -1, stay; j: 4>0 stay. **NE ✓.** Wait — let me re-verify: at (Cooperate, Defect): i playing cooperate gets 0, i playing defect gets -1 → i: 0 > -1, stay ✓. j playing defect gets 4, j playing cooperate gets 0 → j: 4 > 0, stay ✓. **NE ✓**. By symmetry, (Defect, Cooperate)=(4,0) is also NE. So **2 NEs: (Cooperate, Defect) and (Defect, Cooperate)**.
- Pareto: (2,2) cooperate-cooperate is PO (no cell dominates). (-1,-1) defect-defect is dominated by (2,2). The two NEs (4,0) and (0,4) are PO (mutually non-dominated; one player better, the other worse).
- SW max: 4+0=4, 0+4=4, 2+2=4 — three-way tie at SW=4.

**Lesson:** This is NOT the textbook PD (where defect strictly dominates). It's a coordination/anti-coordination game with 2 asymmetric NEs. **If it shows up, work it out using the Pack 02 method — don't try to memorize the answer.**

---

## 4. Module 9 — LLM vs AI Agent + 4 Components (consolidated card)

**LLM vs AI Agent — 1-line:**
> "An LLM is a general-purpose, **stateless** language model with a fixed knowledge cutoff. An AI Agent embeds an LLM plus **persistent state, tool use, memory, and planning**, enabling it to interact with external environments and pursue multi-step goals."

**4 components (verbatim):**

1. **Reflection** — checks errors and improves intermediate results (self-critique loop).
2. **Tool use** — search engines, calculators, databases, APIs, code execution.
3. **Memory** — short-term (current interaction) + long-term (across sessions, often via vector store).
4. **Planning** — break long task into steps; decompose, order, track progress.

---

## 5. Chatbot vs Workflow vs Agent (spectrum)

| | Chatbot | Workflow | Agent |
|---|---|---|---|
| Behaviour | Single response | Predefined steps | Dynamic next step |
| External action | None | Deterministic routing | Tool / memory / control loop |
| Adaptivity | None | Fixed | High |

(Likely 2-mark sub-part.)

---

## 6. Degrees of Autonomy (Module 9 spectrum)

**Low → Medium → High autonomy:**

- **Low:** Model only **suggests** answers (e.g., autocomplete, advisory mode).
- **Medium:** Model **chooses tools** but human approves each action.
- **High:** Model **executes multi-step workflows** with limited supervision.

**Spectrum role names:** Assistant → Tool user → Semi-autonomous → Autonomous.

---

## 7. Coordination Mechanisms (4 named)

These appear together in Bo An's review. If asked "name 4 coordination mechanisms":

1. **Social norms and laws** — implicit/explicit rules constraining agent behavior.
2. **Joint intentions** — shared commitment to a common goal (Cohen-Levesque).
3. **Mutual modelling** — each agent maintains a model of others' beliefs/intentions.
4. **Multi-agent planning** — explicit coordination by reasoning about others' plans.

---

## 8. Sequential Majority + Condorcet Paradox (worked example)

**Sequential majority election (with agenda):** pairwise majority votes in fixed order. Winner of round k advances to round k+1.

**Worked Condorcet paradox example (3 voters, 3 candidates):**

| Voter | Preference |
|-------|------------|
| 1 | A > B > C |
| 2 | B > C > A |
| 3 | C > A > B |

**Pairwise majorities:**
- A vs B: voters 1 + 3 prefer A → **A beats B**
- B vs C: voters 1 + 2 prefer B → **B beats C**
- C vs A: voters 2 + 3 prefer C → **C beats A**

→ **Cycle: A > B > C > A.** No Condorcet winner exists.

**Agenda manipulation:** depending on the order of pairwise votes, you can elect ANY of the 3 candidates:
- Agenda (A vs B, then winner vs C): A beats B → C beats A → **C wins**
- Agenda (B vs C, then winner vs A): B beats C → A beats B → **A wins**
- Agenda (C vs A, then winner vs B): C beats A → B beats C → **B wins**

**Lesson:** sequential majority is **agenda-dependent**; Condorcet paradox shows no rule can avoid cycles when individual preferences are cyclic.

---

## 9. Coalition Structure Generation (Module 8.4 sub-topic)

**Coalition structure** = a partition of N into disjoint coalitions: CS = {C₁, C₂, …, Cₖ}, with Cᵢ ∩ Cⱼ = ∅ and ∪ᵢ Cᵢ = N.

**3 issues in coalition formation (memorize):**

1. **Coalition structure generation** — find the best partition of agents into coalitions. Search space = Bell number (B(n) — exponential).
2. **Coalition values** — given a coalition S, compute v(S). Often game-specific.
3. **Dividing coalition values** — once formed, distribute v(S) among members. Solutions: Core (stability), Shapley value (fairness).

---

# Bonus — 3-Player Shapley Numerical Drill (in case calculation appears)

**Setup:** 3 players {1, 2, 3}. Characteristic function:

| S | v(S) |
|---|------|
| ∅ | 0 |
| {1} | 10 |
| {2} | 20 |
| {3} | 30 |
| {1,2} | 40 |
| {1,3} | 50 |
| {2,3} | 70 |
| {1,2,3} | 100 |

## Method 1 — Permutation enumeration (6 orderings)

For each ordering, compute marginal contribution of each player:

| Order | Marginal Player 1 | Marginal Player 2 | Marginal Player 3 |
|-------|-------------------|-------------------|-------------------|
| 1,2,3 | v({1})−v(∅) = 10 | v({1,2})−v({1}) = 30 | v({1,2,3})−v({1,2}) = 60 |
| 1,3,2 | 10 | v({1,2,3})−v({1,3}) = 50 | v({1,3})−v({1}) = 40 |
| 2,1,3 | v({1,2})−v({2}) = 20 | 20 | 60 |
| 2,3,1 | v({1,2,3})−v({2,3}) = 30 | 20 | v({2,3})−v({2}) = 50 |
| 3,1,2 | v({1,3})−v({3}) = 20 | 50 | 30 |
| 3,2,1 | 30 | v({2,3})−v({3}) = 40 | 30 |
| **Sum** | **120** | **210** | **270** |
| **÷6** | **φ₁ = 20** | **φ₂ = 35** | **φ₃ = 45** |

**Sanity check:** φ₁ + φ₂ + φ₃ = 20 + 35 + 45 = 100 = v(N) ✓ (Efficiency).

## Method 2 — Weight formula

For n=3: |S|=0 → weight 1/3; |S|=1 → 1/6 (×2 sets); |S|=2 → 1/3.

φ₁ = (1/3)·[v({1}) − v(∅)] + (1/6)·[v({1,2}) − v({2})] + (1/6)·[v({1,3}) − v({3})] + (1/3)·[v({1,2,3}) − v({2,3})]
   = (1/3)·10 + (1/6)·20 + (1/6)·20 + (1/3)·30
   = 10/3 + 20/6 + 20/6 + 30/3
   = 10/3 + 10/3 + 10/3 + 30/3
   = 20 ✓ (matches Method 1)

(φ₂ and φ₃ similarly check out.)

---

# 10-minute Recitation Test (after reading this pack)

Tick when you can recite from memory:

- [ ] PD recovery 3 names (program equilibria · mediators · shadow of the future)
- [ ] MAS 1-line definition (cooperate, coordinate, negotiate)
- [ ] LLM vs Agent 1-line difference + 4 components
- [ ] Chatbot/Workflow/Agent 3-row table
- [ ] 4 coordination mechanisms
- [ ] Condorcet paradox example (cyclic preferences) + agenda manipulation
- [ ] Coalition formation 3 issues (CSG / values / dividing)
- [ ] (Bonus) 3-player Shapley method: 6 permutations + average

Done. Coverage now ~98% RED-aligned.
