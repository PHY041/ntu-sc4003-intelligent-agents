---
title: "SC4003 Pack 04 — Policy Iteration / MDP (heavy when present)"
subtitle: "AY2122 19-mark drill + AY2324 discount factor concept"
geometry: margin=0.7in
fontsize: 11pt
mainfont: "Helvetica"
header-includes:
  - \usepackage{fancyhdr}
  - \pagestyle{fancy}
  - \fancyhead[L]{SC4003 Pack 04 — Policy Iteration}
  - \fancyhead[R]{\thepage}
---

# Why this pack

**MDP / Policy iteration** appeared as **19-mark numerical** in AY2122 and **8-mark concept** in AY2223. AY2324 had a 7-mark MDP discount factor concept Q1(b). It rotates with decision network as the heavy Q2 numerical.

**Note:** Value iteration has NEVER appeared (only policy iteration). Don't drill VI.

---

# The Method — Policy Iteration

## Two main steps

### Step 1: Policy Evaluation

Given current policy π, solve for value function V^π(s):

$$V^\pi(s) = R(s) + \gamma \sum_{s'} P(s' | s, \pi(s)) \cdot V^\pi(s')$$

This is a linear system in |S| unknowns. Solve algebraically, OR iterate:

$$V_{i+1}(s) \leftarrow R(s) + \gamma \sum_{s'} P(s' | s, \pi(s)) \cdot V_i(s')$$

For self-loops, isolate V on LHS:

$$(1 - \gamma \cdot P_{\text{self}}) \cdot V(s) = R(s) + \gamma \sum_{s' \neq s} P(s' | s, \pi) \cdot V(s')$$

### Step 2: Policy Improvement

For each state s and each action a, compute:

$$Q(s, a) = R(s) + \gamma \sum_{s'} P(s' | s, a) \cdot V^\pi(s')$$

New policy: $\pi_{i+1}(s) = \arg\max_a Q(s, a)$.

### Iterate until policy unchanged. Report V* and π*.

---

# Drill 1 — AY2122 Q2 (19-mark full numerical) ★

## Setup

2 states {S, S'}. R(S) = 3, R(S') = 2. Actions {a = noop, b = flip}. γ = 0.5.

- Action a (noop) at S: stays at S with prob 1.
- Action a (noop) at S': stays at S' with prob 1.
- Action b (flip) at S: goes to S' with prob 1.
- Action b (flip) at S': goes to S with prob 1.

Initial policy π₀: a in both states.

## Worked answer

### Iteration 1 — Policy Evaluation under π₀ = (a, a)

V(S) = R(S) + γ · V(S) = 3 + 0.5 · V(S)
→ 0.5 · V(S) = 3 → **V(S) = 6**

V(S') = R(S') + γ · V(S') = 2 + 0.5 · V(S')
→ 0.5 · V(S') = 2 → **V(S') = 4**

### Iteration 1 — Policy Improvement

At state S:
- Q(S, a) = 3 + 0.5 · V(S) = 3 + 0.5 · 6 = **6**
- Q(S, b) = 3 + 0.5 · V(S') = 3 + 0.5 · 4 = **5**
- Best: **a** (no change).

At state S':
- Q(S', a) = 2 + 0.5 · V(S') = 2 + 0.5 · 4 = **4**
- Q(S', b) = 2 + 0.5 · V(S) = 2 + 0.5 · 6 = **5**
- Best: **b** (CHANGE!)

New policy π₁ = (a in S, b in S').

### Iteration 2 — Policy Evaluation under π₁

V(S) = 3 + 0.5 · V(S) → **V(S) = 6** (unchanged)

V(S') = R(S') + γ · V(S) [under flip, S' goes to S] = 2 + 0.5 · 6 = **5**

### Iteration 2 — Policy Improvement

At S:
- Q(S, a) = 3 + 0.5 · 6 = **6**
- Q(S, b) = 3 + 0.5 · V(S') = 3 + 0.5 · 5 = **5.5**
- Best: **a** (no change).

At S':
- Q(S', a) = 2 + 0.5 · V(S') = 2 + 0.5 · 5 = **4.5**
- Q(S', b) = 2 + 0.5 · V(S) = 2 + 0.5 · 6 = **5**
- Best: **b** (no change).

**Policy unchanged → CONVERGED.**

### Final answer

**Optimal policy: π*(S) = a (noop), π*(S') = b (flip).**

**V*(S) = 6, V*(S') = 5.**

---

# Drill 2 — AY2324 Q1(b) MDP Discount Factor (7 marks)

## Question (verbatim)

"When calculating the utility of a state sequence in Markov Decision Processes (MDP), why is it necessary to include a discount factor? What will be the effect if the discount factor is set higher or lower, respectively?"

## Answer

**Why a discount factor γ ∈ (0, 1) is needed:**

1. **Bounded utility.** Without discounting, the infinite sum Σ R(sₜ) over an infinite horizon could be unbounded (especially in non-terminating MDPs). With γ < 1: Σ γᵗ R(sₜ) ≤ R_max / (1 − γ), which is finite. Mathematical convergence is guaranteed.

2. **Algorithm convergence.** Both value iteration and policy iteration require γ < 1 to converge (γ = 1 doesn't satisfy the contraction-mapping condition).

3. **Models human-like preference for immediate rewards** — a reward now is preferred to the same reward in the distant future. Reflects time value, uncertainty about future, and finite agent lifespan.

**Effect of higher γ (closer to 1):**

- Agent is more **far-sighted** (cares about distant future).
- Optimal policies favor strategies with delayed but larger rewards.
- Slower algorithm convergence.
- Risk: utility approaches infinity if γ → 1; numerical issues.

**Effect of lower γ (closer to 0):**

- Agent is more **myopic** (only cares about immediate reward).
- Policies favor actions that maximize R(s) right now, ignoring future.
- Faster convergence.
- Risk: agent may take greedy actions that look good now but lead to bad states.

---

# MDP Conceptual Recall (likely in a Q1 sub-part)

| Concept | 1-line definition |
|---------|-------------------|
| **MDP tuple** | ⟨S, A, P, R, γ⟩: states, actions, transition probs, reward, discount |
| **Bellman equation** | V(s) = R(s) + γ · max_a Σ_{s'} P(s'|s,a) · V(s') |
| **Markov property** | P(s' | s, a, history) = P(s' | s, a) — depends only on current state-action |
| **Policy π** | Mapping S → A; the "solution" to an MDP |
| **Optimal π*** | argmax_π V^π(s) for all s; same π* maximizes V at every state |
| **Value Iteration** | Iteratively apply Bellman max-update until convergence (all in one) |
| **Policy Iteration** | Alternate evaluation + improvement until policy unchanged |
| **Discounted utility bound** | Σ γᵗ R(sₜ) ≤ R_max / (1 − γ) |

---

# Common pitfalls

1. **Self-loops:** when state stays under chosen action, you get V(s) = R(s) + γ·V(s) → solve for V on LHS as V(s) = R(s) / (1 − γ).
2. **Forgetting γ in Q-value computation.**
3. **Wrong stopping criterion:** policy iteration stops when **policy unchanged**, not when V is stable (V can shift slightly between iterations even if policy is fixed).
4. **Confusing transition direction:** P(s' | s, a) is the prob of going TO s' FROM s.

---

# Recall card

- [ ] Two main steps: **Evaluation + Improvement**
- [ ] Bellman equation (verbatim)
- [ ] Self-loop trick: V = R / (1−γ)
- [ ] Discount factor: bounds utility + ensures convergence + models impatience
- [ ] Higher γ → far-sighted, slower convergence; lower γ → myopic, faster
- [ ] AY2122 final answer: V*(S)=6, V*(S')=5; π* = (a, b)
