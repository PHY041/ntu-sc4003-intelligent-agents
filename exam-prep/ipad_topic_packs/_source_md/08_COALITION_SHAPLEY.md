---
title: "SC4003 Pack 08 — Coalition / Shapley / Core (5/5, ~5 marks)"
subtitle: "Concepts + applications (Shapley NEVER computed numerically in 5 yrs)"
geometry: margin=0.7in
fontsize: 11pt
mainfont: "Helvetica"
header-includes:
  - \usepackage{fancyhdr}
  - \pagestyle{fancy}
  - \fancyhead[L]{SC4003 Pack 08 — Coalitions}
  - \fancyhead[R]{\thepage}
---

# Why this pack

**Coalition / Shapley / Core appears in 5/5 papers** as Q3 sub-part (~4-5 marks).

**KEY EMPIRICAL INSIGHT:** despite Bo An red-flagging "How to calculate Shapley", **a full numerical 3-player Shapley calculation has NEVER appeared in 5 years**. Past papers test it **conceptually**:
- "Difference between core and Shapley" (1819, 2223)
- "Stability vs fairness" (2122)
- "Core check on a simple game" (2021)
- "Shapley applied to data pricing" (2324)

**Drill the concepts + 1 worked example. Don't over-invest in 4-player computation.**

---

# Definitions (memorize)

## Coalitional game

⟨N, v⟩ where:
- N = set of players
- v: 2^N → ℝ, the **characteristic function**, with v(∅) = 0
- v(S) = value the coalition S can achieve on its own

## Superadditivity

For all S, T ⊆ N with S ∩ T = ∅: v(S ∪ T) ≥ v(S) + v(T).

(Coalitions can always do at least as well by joining.)

## Core

A payoff vector x = (x₁, ..., xₙ) ∈ ℝⁿ is in the **core** iff:

(a) **Efficiency:** Σᵢ xᵢ = v(N)

(b) **Coalitional rationality:** ∀ S ⊆ N, Σᵢ∈S xᵢ ≥ v(S)

**Interpretation:** no sub-coalition can profitably defect. The core is a **set** of payoff vectors; it can be **empty**.

## Shapley value

$$\varphi_i(v) = \sum_{S \subseteq N \setminus \{i\}} \frac{|S|! \cdot (n - |S| - 1)!}{n!} \cdot [v(S \cup \{i\}) - v(S)]$$

**Equivalent definition:** average marginal contribution over all n! orderings of players.

## Shapley's 4 axioms (memorize names + 1-line each)

1. **Efficiency:** Σᵢ φᵢ(v) = v(N).
2. **Symmetry:** if i and j are interchangeable in v (same marginal contribution to every coalition), then φᵢ = φⱼ.
3. **Dummy / Null player:** if v(S ∪ {i}) = v(S) for all S, then φᵢ = 0.
4. **Additivity (Linearity):** φᵢ(v + w) = φᵢ(v) + φᵢ(w).

---

# Core vs Shapley — Comparison Table (verbatim repeat in 1819 & 2223)

| Aspect | Core | Shapley value |
|--------|------|---------------|
| Concept | **Stability** | **Fairness** |
| Type | A SET of payoff vectors | A SINGLE payoff vector |
| Conditions | Σxᵢ = v(N) AND ∀S: Σᵢ∈S xᵢ ≥ v(S) | Average marginal contribution formula |
| Existence | May be **EMPTY** | Always **EXISTS, UNIQUE** |
| Interpretation | "No coalition wants to defect" | "Each player paid by average marginal contribution" |
| Computational | LP feasibility check | Σ over n! permutations (exponential) |

**Key:** Shapley is not always in the core; the core may be empty even when Shapley is well-defined.

---

# Worked Example — AY2021 Q3(d) Core check

## Setup

2-player game with v({1}) = 7, v({2}) = 13, v({1, 2}) = 25.

## Q: Explain the core via this example.

### Answer

**Core conditions:**
1. Efficiency: x₁ + x₂ = 25.
2. ∀S: Σ ≥ v(S):
   - S = {1}: x₁ ≥ 7
   - S = {2}: x₂ ≥ 13
   - S = {1, 2}: x₁ + x₂ ≥ 25 (already implied by efficiency)

**Solving:** x₁ ≥ 7, x₂ = 25 − x₁ ≥ 13 → x₁ ≤ 12.

**Core = {(x₁, x₂) : 7 ≤ x₁ ≤ 12, x₂ = 25 − x₁}.**

**Non-empty.** Any payoff in this range is stable (no single player can profitably defect since each gets at least their solo value).

### Bonus — Shapley for same game

φ₁ = ½ · (v({1}) − 0) + ½ · (v({1,2}) − v({2}))
   = ½ · 7 + ½ · (25 − 13)
   = 3.5 + 6 = **9.5**

φ₂ = ½ · (v({2}) − 0) + ½ · (v({1,2}) − v({1}))
   = ½ · 13 + ½ · (25 − 7)
   = 6.5 + 9 = **15.5**

Sanity: φ₁ + φ₂ = 25 ✓.

Is Shapley in the core? Check 7 ≤ 9.5 ≤ 12 ✓. **Yes.**

---

# AY2324 Q3(e) — Shapley for Data Pricing (4 marks)

## Question (verbatim)

"Data pricing is to price data as an asset to promote the healthy development of data sharing, exchange, and reuse. Can Shapley value be applied for data pricing? Explain why."

## Answer

**Yes**, the Shapley value is well-suited for data pricing in collaborative settings:

### Why it fits

- Each data contributor is treated as a **player** in a coalitional game.
- v(S) = utility (e.g., model accuracy, predictive power) of the model trained on data subset S.
- φᵢ = the **fair payment** to contributor i, equal to their **average marginal contribution** to model utility across all possible data subsets.

### Properties that make it appropriate

1. **Efficiency:** total payment = total value v(N) — no money lost.
2. **Symmetry:** two equivalent contributors get equal pay.
3. **Dummy:** contributors whose data adds no value get 0 (no free riders).
4. **Additivity:** if data is reused across two models, payments compose linearly.

### Practical considerations

- **Computational cost:** Shapley is exponential in |N|. For large data markets, use **Monte Carlo sampling** (random permutations) to approximate.
- **Strategic considerations:** Shapley assumes truthful reporting of data utility. In adversarial settings, may need additional incentive mechanisms (VCG-style).
- **Real applications:** federated learning compensation, data marketplaces (e.g., DataShapley, KNN-Shapley).

---

# Stability vs Fairness (AY2122 Q3(d))

## Question

"Explain stability and fairness of a coalition structure."

## Answer

- **Stability** (captured by **core**): no sub-coalition can profitably break away. A coalition structure is stable if no group of players has incentive to deviate. The core is the set of stable payoff distributions; if non-empty, agents won't break the grand coalition.

- **Fairness** (captured by **Shapley value**): each agent receives a payoff proportional to their marginal contribution averaged over all orderings. Fairness ≠ stability — a fair (Shapley) allocation may not be stable (i.e., not in the core), and vice versa.

**Trade-off:** stability is about strategic incentives (no one wants to leave); fairness is about equity (no one is over- or under-paid). Some games have both (Shapley in core); some have neither (empty core).

---

# Recall card

- [ ] Coalitional game tuple ⟨N, v⟩ + characteristic function
- [ ] Superadditivity definition
- [ ] Core conditions (a) + (b); may be empty
- [ ] Shapley formula (verbatim) + n=3 weights (1/3, 1/6, 1/3)
- [ ] 4 axioms (Efficiency, Symmetry, Dummy, Additivity)
- [ ] Core vs Shapley table (memorize)
- [ ] Worked: v(1)=7, v(2)=13, v(12)=25 → Core = [7,12]; Shapley = (9.5, 15.5)
- [ ] Shapley for data pricing: 4 axioms map to fair-payment desiderata
- [ ] Stability (core) vs Fairness (Shapley) distinction
