---
title: "SC4003 Pack 10 — Q1 Short-Answer Grab-Bag"
subtitle: "Control loop / env props / decision theory / agent runs / MAS objection"
geometry: margin=0.7in
fontsize: 11pt
mainfont: "Helvetica"
header-includes:
  - \usepackage{fancyhdr}
  - \pagestyle{fancy}
  - \fancyhead[L]{SC4003 Pack 10 — Q1 Short Answers}
  - \fancyhead[R]{\thepage}
---

# Why this pack

**Q1 every year is a 25-mark grab-bag of 4 short sub-parts.** Topics rotate from this list. Memorize the 1-line answers; under exam time pressure, just write the named items.

---

# Topics that may appear (with answers)

## 1. 5 Computing Trends (1.5/5 hits, verbatim 2x)

**Q:** "List FIVE ongoing trends that led to the multi-agent systems field."

**A:**
1. **Ubiquity** — pervasiveness, processing power everywhere.
2. **Interconnection** — networked, distributed.
3. **Intelligence** — complexity of automatable tasks has grown.
4. **Delegation** — control given to computers, even safety-critical.
5. **Human-orientation** — programming abstractions get higher and more human-like.

---

## 2. "Social" Property + Trend (1.5/5 verbatim repeat)

**Q:** "What does the 'social' property mean? Which of the 5 trends made it possible?"

**A:**
- **Social** = ability of an agent to interact with other agents (and humans) via agent-communication language to **cooperate, coordinate, and negotiate**.
- **Trend: Interconnection** (networked computers allow agents to find and communicate).

---

## 3. Agent vs Object (4 differences, AY1819 Q1(c) — 8 marks)

**Q:** "List FOUR main differences between agents and objects."

**A:**
1. **Autonomy:** agents decide for themselves whether to perform an action on request; objects do whatever called.
2. **Flexible behavior:** agents are reactive + proactive + social; OOP says nothing about flexibility.
3. **Active vs passive:** each agent has its own thread of control; objects are typically passive.
4. **Self-interest possible:** agents may be self-interested; objects share a common goal (the program).

(**Slogan to remember:** "Objects do it for free; agents do it because they want to; agents do it for money.")

---

## 4. Pure-reactive vs State-based agents (AY1819 Q1(d) — 5 marks)

**Q:** "Main difference between purely reactive and state-based agent."

**A:**
- **Purely reactive:** action depends only on **current percept**; no memory. action: E → Ac. Example: thermostat.
- **State-based:** maintains an **internal state I**. see: E → Per; action: I → Ac; next: I × Per → I.

**Scenario for state-based:** any task requiring memory of past observations, e.g., navigating a maze (need to remember which paths tried), or a chess-playing agent (need history of moves).

---

## 5. Achievement vs Maintenance Tasks (AY2122 Q1(b) — 4 marks)

**A:**
- **Achievement task:** goal set G ⊆ E; succeed if you reach any g ∈ G. (e.g., "deliver package to room 3.")
- **Maintenance task:** bad set B ⊆ E; succeed if you avoid all b ∈ B forever. (e.g., "keep temperature below 80°F.")

---

## 6. 5 Environment Properties (1.5/5 hits)

| Axis | Easy end | Hard end | Chess | Taxi |
|------|----------|----------|-------|------|
| Accessibility | Accessible (full info) | Inaccessible | Accessible | Inaccessible |
| Determinism | Deterministic | Non-deterministic | Deterministic | Non-deterministic |
| Episodicity | Episodic | Non-episodic | Non-episodic | Non-episodic |
| Dynamism | Static | Dynamic | Static | Dynamic |
| Discreteness | Discrete | Continuous | Discrete | Continuous |

**Why static vs dynamic matters:** in dynamic env, agent needs **reactive** capability — must respond to changes that occur during deliberation. (AY2122 Q1(c).)

---

## 7. Agent Runs Formalism (AY2122 Q1(d) — 12 marks)

**Q template:** Given Env = ⟨E, e₀, τ⟩ with explicit τ-rules, and 2 agents Ag₁, Ag₂. List all runs of each agent; compute expected utility.

**Method (memorize):**
1. Enumerate runs by tracing Ag(state) → action → τ; branch on every non-deterministic τ.
2. Each run terminates when no τ is defined for (current_state, agent_action).
3. |r| = number of states in run.
4. EU(Ag) = Σ_r P(r | Ag, Env) · U(r). **Sanity check:** Σ P(r) over runs of one agent = 1.

**Pick optimal:** Ag* = argmax EU(Ag).

---

## 8. Optimal vs Bounded-Optimal Agent (AY2021 Q1(b) — 5 marks)

**A:**
- **Optimal agent:** Ag_opt = argmax_{Ag ∈ AG} EU(Ag, Env). Considers all possible agents in the universal class AG.
- **Bounded-optimal agent:** Ag_opt = argmax_{Ag ∈ AG_m} EU(Ag, Env), where AG_m = agents implementable on machine m. Restricts to physically-realizable agents.

**Why bounded-optimality is the practical notion:** the universal optimal agent may require infinite memory or unbounded computation; bounded-optimality is what we can actually engineer.

---

## 9. Agent Synthesis Properties (AY2021 Q1(d) — 6 marks)

**A:** Two desirable properties of an agent synthesis algorithm `syn` that takes an environment + task spec and outputs an agent:

- **Soundness:** every agent that `syn` returns is correct (succeeds on the task). syn doesn't hallucinate broken agents.
- **Completeness:** if a correct agent exists, `syn` returns one. syn doesn't miss feasible solutions.

**Trade-off:** sound + complete is the gold standard but often computationally infeasible; weakening completeness (heuristic search) is common in practice.

---

## 10. MDP Discount Factor (AY2324 Q1(b) — 7 marks)

**A:** See Pack 04 for full answer. Key points:
- **Why γ < 1:** bounded utility (Σγᵗ R ≤ R_max/(1−γ)) + algorithm convergence + models impatience.
- **Higher γ:** more far-sighted; slower convergence; risk of unbounded values.
- **Lower γ:** more myopic; faster convergence; risk of greedy short-term actions.

---

## 11. Decision Network 3 Node Types (AY2122 Q1(a), AY2223 Q2(a) — 3 marks)

**A:** See Pack 03 for details.
1. **Chance node** (oval): random variable + CPT.
2. **Decision node** (rectangle): agent's choice.
3. **Utility node** (diamond): utility as function of parents.

---

## 12. Reactive Agent Formal Model (AY2223 Q1(c) — 6 marks)

**Q:** Given functions see: E → Per, action: Per* → A. Diagram + behaviour explanation.

**A:**
- **see(e)** maps environment state e to a perception.
- **action(percept_history)** maps the sequence of past percepts to an action.

**Diagram:** environment ↔ agent loop:
```
e (env state) → see → percept → percept_history → action → α (action) → τ → new e
```

**Behaviour:** at each cycle, agent observes env → builds up percept history → selects action based on entire history → action affects environment via τ → cycle repeats.

**Note:** **action: Per* → A** means action depends on entire history, not just current percept (state-based, not pure-reactive).

---

## 13. MAS Objection Rebuttals (1.5/5 hits, verbatim 2x)

### "Isn't MAS just distributed/concurrent systems?" (AY1819)

1. MAS agents are **autonomous** — decide for themselves; distributed systems assume cooperation.
2. MAS agents are **self-interested** — may have conflicting goals; distributed systems share a goal.
3. MAS focuses on **negotiation** for self-interested agents; distributed focuses on resource sharing.

### "Isn't MAS just social science?" (AY2021, AY2324)

1. MAS focuses on **engineering computational systems** with concrete protocols (CN, auctions, Shapley).
2. MAS handles **algorithmic complexity** (NP-hardness of voting manipulation).
3. **Cross-fertilization, not subsumption** — artificial societies need not mirror human ones.

### "Isn't MAS just game theory?" (rare but possible)

1. **Game theory is descriptive**; MAS is computational/engineering.
2. **Game theory ignores bounded resources**; MAS considers algorithm runtime.
3. MAS bridges game-theoretic theory with practical multi-agent algorithms.

---

# Recall card

For each topic above, write 1-line answer from memory. Time yourself: target **3 minutes per topic** (so 13 topics × 3 min = ~40 min total).

- [ ] 5 trends names
- [ ] Social property + Interconnection trend
- [ ] 4 agent-vs-object differences + slogan
- [ ] Pure-reactive vs state-based + scenario
- [ ] Achievement vs maintenance task
- [ ] 5 env properties (axes only) + chess vs taxi
- [ ] Agent runs method (P · U sum)
- [ ] Optimal vs bounded-optimal
- [ ] Soundness + Completeness
- [ ] MDP discount factor (3 reasons + higher/lower effects)
- [ ] 3 decision-network node types
- [ ] Reactive agent see/action signatures
- [ ] 3 MAS objection rebuttals (distributed / social-sci / game-theory)
