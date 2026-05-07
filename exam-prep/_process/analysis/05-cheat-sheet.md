# SC4003 — A4 Cheat Sheet (HAND-COPY this onto one A4 double-sided)

**Rule:** only short, dense, verbatim items go on the sheet. Reasoning lives in your head.
**Layout:** Front = Bo An's half (MAS / game theory / auctions / voting / coalitions / AI Agent). Back = Zhang Jie's half (utility / decision networks / MDP / BDI / architectures).

---

## FRONT — Bo An's half (Modules 6-9)

### [1] Shapley value (Module 8.4) — CRITICAL, 95% exam confidence

φᵢ(v) = Σ_{S ⊆ N\{i}} [|S|! · (n-|S|-1)! / n!] · [v(S∪{i}) - v(S)]

Equivalent: average marginal contribution over n! orderings.

**n=3 weights:** |S|=0 → 1/3   |S|=1 → 1/6 (×2 sets)   |S|=2 → 1/3

**Properties (4):**
1. Efficiency: Σφᵢ = v(N)
2. Symmetry: i, j interchangeable → φᵢ = φⱼ
3. Dummy: v(S∪{i}) = v(S) ∀S → φᵢ = 0
4. Additivity: φᵢ(v+w) = φᵢ(v) + φᵢ(w)

**Core:** x = (x₁,…,xₙ) is in core iff (a) Σxᵢ = v(N) AND (b) ∀S, Σ_{i∈S} xᵢ ≥ v(S). Core can be empty.

---

### [2] Auctions (Module 8.2) — 90% confidence

| Auction | Open/Sealed | Direction | Pays | Truthful |
|---|---|---|---|---|
| English | Open | Ascending | Final highest | Weakly |
| Dutch | Open | Descending | Bid accepted | No |
| First-price sealed-bid | Sealed | — | Own bid | No (shade down) |
| **Vickrey** (2nd-price sealed) | Sealed | — | **2nd-highest** | **Yes** |

**Vickrey truthfulness proof (b vs v):**
- b > v: may win at price > v (negative utility); never strictly better than b=v.
- b < v: may lose auction you'd have won < v (forgo gain); never strictly better.
- ∴ b=v weakly dominates.

**VCG:** generalize Vickrey to combinatorial. Winner pays externality on others. Incentive-compatible.

---

### [3] Voting (Module 8.3) — 85% confidence

**Borda:** m candidates → m-1 / m-2 / … / 0 points by rank. Sum across voters.

**Plurality:** count first-place votes. **Manipulable** (tactical voting): switch top vote when your top can't win to elect 2nd-best over least-preferred.

**Pareto property:** all voters prefer A>B → aggregate ranks A>B.
**IIA:** social ranking of A,B depends only on individual A,B rankings, not C.

**Arrow's impossibility:** ≥3 alternatives + unrestricted domain + Pareto + IIA + non-dictatorship → impossible.

**Condorcet's paradox:** A>B>C, B>C>A, C>A>B → cyclic majority, no Condorcet winner.

---

### [4] Game theory (Module 8.1) — 80% confidence

**Solution concepts (4):**
- **Dominant strategy:** best for i regardless of others.
- **Nash equilibrium:** no agent unilaterally improves.
- **Pareto optimal:** no one better-off without making another worse-off.
- **Social welfare max:** maximize Σᵢ uᵢ.

**Bo An's PD matrix:**

|  | j defect | j cooperate |
|---|---|---|
| i defect | (-1, -1) | (4, 0) |
| i cooperate | (0, 4) | (2, 2) |

- DS for both: defect (i: -1>0, 4>2 ✓)
- NE: (D, D) = (-1, -1), unique
- Pareto-optimal: (C,C)=(2,2); (D,C)=(4,0); (C,D)=(0,4). NE is NOT Pareto-optimal.
- Social welfare max: (C,C) and (D,C) both = 4.

**Cooperation recovery (3 names):** Program equilibria · Mediators · Shadow of the future.

---

### [5] Cooperation (Module 7) — 70% confidence

**Contract Net 5 stages** (memorize):
1. Recognition
2. Announcement
3. Bidding
4. Awarding
5. Expediting

**Cooperative Distributed Problem Solving (3 stages):** Problem decomposition · Sub-problem solution · Answer synthesis.

**Inconsistency handling (3 ways):** Don't allow · Resolve · Degrade gracefully.

**Coordination (4):** Social norms/laws · Joint intentions · Mutual modelling · Multi-agent planning.

**Task vs Result sharing:**
| | Task sharing | Result sharing |
|---|---|---|
| Mechanism | Contract Net | Blackboard / Subscribe-notify |
| Direction | Tasks distributed down | Partial results pushed |

---

### [6] AI Agent (Module 9 — NEW for 2026, 60% confidence)

**LLM vs Agent:** LLMs are stateless / ungrounded / knowledge-cutoff. Agents need external interaction + memory + reflection.

**Spectrum:** Chatbot (single response) → Workflow (predefined steps, deterministic) → Agent (dynamic next step, tool / memory / control loop).

**4 core components:**
1. **Reflection** — checks errors, improves intermediate results.
2. **Tool use** — search, calculators, APIs, code execution.
3. **Memory** — short-term (current interaction) + long-term (across sessions).
4. **Planning** — break long task into steps; decompose, order, track.

**Autonomy spectrum:** Low (suggests) → Medium (tools w/ approval) → High (multi-step, limited supervision).

⚠️ **RL OUT OF SCOPE** — do NOT mention PPO / GRPO / GAE.

---

## BACK — Zhang Jie's half (Modules 0-4)

### [7] Expected utility of agent (Module 1-2)

EU(Ag) = Σ_r P(r | Ag, Env) · U(r), where r runs over all runs.

Enumerate runs: Ag(state) → action; branch on every non-deterministic τ; run ends when no τ defined.

|r| = number of states in run. Sanity check: Σ P(r | Ag) = 1.

---

### [8] Exponential utility (Module 2)

**U(x) = -e^(-x/R)** — risk-averse, R = risk tolerance.

EU(lottery) = Σ pᵢ · (-e^(-xᵢ/R)).

**Indifference R:** set U(certain) = EU(lottery). For 50/50 lottery (win L / win 0) vs certain $C:

e^(-C/R) = 0.5 · e^(-L/R) + 0.5

**Substitution trick:** y = e^(-C/R), then e^(-L/R) = y^(L/C). Solve for y, then R = -C / ln(y).

Example: C=$100, L=$500 → 0.5y⁵ - y + 0.5 = 0; y ≈ 0.52 → R ≈ 153.

---

### [9] Decision network EU (Module 3)

For each decision d, marginalise hidden chance vars:
P(outcome | d) = Σ_h P(outcome | d, h) · P(h | d)

EU(d) = Σ_outcome P(outcome | d) · U(outcome).

Pick argmax_d EU(d).

---

### [10] VOI / sequential test (Module 3)

1. E(action without info) for each action; baseline = max.
2. For each test outcome o: P(o) by total prob; P(state | o) by Bayes.
3. V*(o) = max(E(action | o), 0).
4. E(test strategy) = -cost + Σ_o P(o) · V*(o).
5. Test only if E(test) > baseline.

**Bayes:** P(state | evidence) = P(evidence | state) · P(state) / Σ P(evidence | state) · P(state).

---

### [11] Policy Iteration / MDP (Module 3)

**Bellman:** V^π(s) = R(s) + γ Σ P(s' | s, π(s)) · V^π(s')

With self-loops: (1 - γ·P_self) · V(s) = R(s) + γ · Σ_{s'≠s} P(s' | s, π) · V(s')

**Improve:** Q(s, a) = R(s) + γ Σ P(s' | s, a) · V^π(s'). New π(s) = argmax_a Q(s, a).

Iterate evaluate → improve → stop when π unchanged.

---

### [12] BDI / Practical Reasoning (Module 4)

**Practical reasoning** = reasoning toward **actions**. **Theoretical** = toward **beliefs**.

**2 activities:**
- **Deliberation** — what state to achieve → output: **intentions**.
- **Means-ends reasoning** — how to achieve → output: **plan**.

**BDI control loop V1 (verbatim):**
```
while true:
  observe world; update model;
  deliberate next intention;
  means-ends reason → plan;
  execute plan
```

**4 functions (Wooldridge):**
- **brf**(beliefs, percept) → beliefs (belief revision)
- **options**(beliefs, intentions) → desires
- **filter**(beliefs, desires, intentions) → intentions
- **plan**(beliefs, intentions) → action plan

**Bratman quote:** "once I intend X, the matter is settled" — intentions stronger than desires; you don't keep re-weighing.

**STRIPS operator:** name + preconds + delete-list + add-list.

---

### [13] Deductive agents (Module 4)

**Framework:** ρ = rules; Δ = KB describing world; Δ ⊢_ρ φ means φ provable.

**Algorithm:**
```
for a ∈ Ac: if Δ ⊢_ρ Do(a) return a       (prescribed)
for a ∈ Ac: if Δ ⊢_ρ ¬Do(a) return a      (not excluded)
return null
```

**3 problems (slide-verbatim):**
1. Transduction (camera → Dirt(0,1))
2. **Calculative rationality** — assumes static world
3. First-order logic decision = **undecidable**

**3 typical solutions:** weaken logic · symbolic non-logical reps · shift reasoning to design-time.

(Bonus essay padding: frame · ramification · qualification problems — classical AI but NOT on Zhang Jie's slide.)

---

### [14] AGENT0 / PLACA (Shoham, AOP)

**AOP** = Agent-Oriented Programming, "societal view of computation," programs in terms of belief / commitment / intention.

**AGENT0 — 4 components:**
1. Capabilities (things agent can do)
2. Initial **beliefs**
3. Initial **commitments** (things agent will do)
4. **Commitment rules** ← key

**Commitment rule has 3 parts:**
(message-condition, mental-condition, action)

**3 message types:** requests · unrequests · informs.

**PLACA** (Thomas 1993) — successor to AGENT0; adds planning + high-level goal communication via **mental change rules**.

---

### [15] Reactive — Brooks's Subsumption (CRITICAL essay)

**Building block:** **AFSM** (Augmented Finite State Machine) — outputs are simple functions of inputs and local vars; inputs **suppressed**, outputs **inhibited** → higher layers subsume lower.

**Brooks's 3 theses:**
1. Intelligence WITHOUT explicit representations
2. Intelligence WITHOUT explicit abstract reasoning
3. Intelligence is **emergent**

**2 key ideas:** Situatedness/embodiment · Intelligence emerges from agent-environment interaction ("in the eye of the beholder").

**Quote:** "The world really is a rather good model of itself."

**Steels' Mars Explorer (5 rules, lowest # = highest priority):**
1. obstacle → change direction
2. carrying + at base → drop samples
3. carrying + not at base → travel up gradient
4. detect sample → pick up
5. true → move randomly (default)

**5 advantages:** Simplicity · Economy · Computational tractability · Robustness · Elegance.

**5 limitations:**
1. Need sufficient local info (no env model)
2. Short-term view, no non-local info
3. Hard to learn
4. Hard to engineer (emergence, no methodology)
5. Hard to handle large numbers of behaviours

---

### [16] Hybrid architectures — Layering (Module 4)

**2 named:** TouringMachines · InteRRaP. Reactive component usually has precedence.

| | Horizontal | Vertical |
|---|---|---|
| Each layer | Connected to BOTH sensory + action | Sensory in/out via at most one layer |
| With m actions, n layers | **m^n** interactions | **m²(n-1)** interactions |
| Bottleneck | Yes (central arbiter) | No |
| Fault-tolerant | Yes (layers independent) | No |

**Compute on cue:** m=3, n=4 → horizontal = 3⁴ = 81; vertical = 9·3 = 27.

---

### [17] Environment properties — 5 axes (Module 2, near-guaranteed Q)

| Axis | Easy end | Hard end |
|------|----------|----------|
| Accessibility | Accessible (full info) | Inaccessible |
| Determinism | Deterministic | Non-deterministic |
| Episodicity | Episodic | Non-episodic |
| Dynamism | Static | Dynamic |
| Discreteness | Discrete | Continuous |

Chess = accessible/deterministic/non-episodic/static/discrete. Taxi = inaccessible/non-deterministic/non-episodic/dynamic/continuous.

**Abstract architecture formalism (Module 2):**
- Env = ⟨E, e₀, τ⟩, where τ : R^Ac → 2^E (state-transformer).
- Run r = (e₀, α₀, e₁, α₁, …). Agent: Ag : R^E → Ac.
- **Purely reactive:** action : E → Ac.
- **With state:** see : E → Per; action : I → Ac; next : I × Per → I.

---

### [18] 6 rationality axioms (Module 3) — easy 6 marks

1. **Orderability** — A≻B ∨ B≻A ∨ A~B
2. **Transitivity** — A≻B ∧ B≻C ⇒ A≻C
3. **Continuity** — A≻B≻C ⇒ ∃p [p,A; 1-p,C] ~ B
4. **Substitutability** — A~B ⇒ [p,A; 1-p,C] ~ [p,B; 1-p,C]
5. **Monotonicity** — A≻B ⇒ (p≥q ⇔ [p,A;1-p,B] ⪰ [q,A;1-q,B])
6. **Decomposability** — compound lottery = single-stage equivalent

→ Utility Principle: U(A) > U(B) ⇔ A ≻ B. MEU: U(L) = Σ pᵢ U(Sᵢ).

**Discounted utility bound:** Σ γᵗ R(sₜ) ≤ R_max / (1−γ).

**MAUT multiplicative form (3 attrs, MUI):**
U = k₁U₁ + k₂U₂ + k₃U₃ + k₁k₂U₁U₂ + k₂k₃U₂U₃ + k₃k₁U₃U₁

---

### [19] Dennett's 3 stances (Module 2, easy 3 marks)

1. **Physical** — mass, energy, physics
2. **Design** — purpose, function
3. **Intentional** — beliefs, desires, intentions

1st-order intentional: beliefs/desires. 2nd-order: beliefs about beliefs.

**Agents vs Objects slogan:** "Objects do it for free; agents do it because they want to; agents do it for money."

---

### [20] Tileworld (Module 1-2)

2D grid; agent pushes tiles into holes; holes appear/disappear randomly. Used to study reactive-vs-proactive balance. **Bold vs cautious commitment** — bold ignores changes (faster but may waste effort); cautious replans frequently. Optimal commitment depends on environment dynamism rate γ.

---

### [21] Flexibility 3 properties (Module 2)

Intelligent agent = autonomous agent with **flexible** behaviour:
- **Reactive** — responds to changes in time
- **Proactive** — generates goals, takes initiative
- **Social** — interacts with other agents (agent-comm language)

"Designing one that balances reactive vs proactive remains an open problem." (quotable)

---

## Margin notes — last-minute formulas

- Σ probabilities = 1 (sanity check every Bayes problem)
- Σφᵢ = v(N) (sanity check every Shapley problem)
- |bid − value| ≥ 0 (Vickrey: b > v can lose money; b < v can lose deal)
- Borda: rank i gives (m − i) points, where i = 0-indexed top rank
- y / y⁵ trick: only when lottery payoff is 5× the certain payoff

---

End. Hand-copy this onto ONE A4 sheet, double-sided, in your own handwriting (NTU rule: handwritten only, not printed). Use both sides. Section headers in CAPS for fast lookup during exam.
