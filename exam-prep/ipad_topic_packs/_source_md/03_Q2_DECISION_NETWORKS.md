---
title: "SC4003 Pack 03 — Q2 Decision Networks (25 marks)"
subtitle: "Coffee-robot template (4.5/5 hits) + Bayes flu variant"
geometry: margin=0.7in
fontsize: 11pt
mainfont: "Helvetica"
header-includes:
  - \usepackage{fancyhdr}
  - \pagestyle{fancy}
  - \fancyhead[L]{SC4003 Pack 03 — Decision Networks}
  - \fancyhead[R]{\thepage}
---

# Why this pack matters

**Decision network appeared in 4.5/5 past papers** as Q2 (~25 marks). The **coffee-robot template was reused VERBATIM in AY1819 and AY2324** — same 3-part structure, only numbers changed.

**Highest-yield single drill in the entire 5-year corpus.**

---

# The Method — 3 node types + EU computation

## 3 Node types (memorize verbatim)

1. **Chance node** (oval/circle) — random variable with conditional probability table.
2. **Decision node** (rectangle) — agent's choice/action.
3. **Utility node** (diamond) — utility as a function of parents.

## Drawing rules

- Edges from chance/decision parents → child (chance or decision).
- Edges from all relevant parents → utility node.
- Information arcs (dashed) from chance → decision when value is observed before deciding.

## Expected Utility computation

**For each value of the decision variable d:**

1. Compute P(outcome | d) by marginalising chance variables (law of total probability).
2. Compute EU(d) = Σ_outcome P(outcome | d) · U(outcome).
3. **Pick the d with maximum EU.**

**Sequential decision (when there's a sub-decision after observing chance):**

EU(outer = Yes) = Σ_chance_value P(chance) · max_inner_decision U(combination)

This is the "nested optimal" pattern. Use it for coffee-robot Part (c).

---

# Drill 1 — AY2324 Q2 Coffee-Robot ★★★ (highest priority)

## The problem (verbatim)

John needs to decide whether or not to get coffee for his friend Jenny. Because the floor is slippery, there is a probability of **0.5** that John will drop the coffee when he gets the coffee. If John has dropped the coffee, he has the option to clean up the floor.

**Utility table:**

| Get coffee | Coffee dropped | Clean up | Utility |
|------------|----------------|----------|---------|
| No | No | No | 0 |
| No | No | Yes | -20 |
| Yes | No | No | 80 |
| Yes | No | Yes | -30 |
| Yes | Yes | No | -100 |
| Yes | Yes | Yes | -120 |

## Worked answer

### (a) [10 marks] 3 node types + draw

**Three node types:**

1. **Chance node (oval):** `Coffee_dropped` — Bernoulli with P(drop | get) = 0.5.
2. **Decision nodes (rectangle):** `Get_coffee`, `Clean_up`.
3. **Utility node (diamond):** `Utility` — function of all 3 above per the table.

**The actual diagram you draw on the exam paper:**

```
        +------------------+
        |   Get_Coffee?    |   <-- Decision (rectangle)
        |     Y / N        |
        +--------+---------+
                 |
                 v   (solid arrow)
        (   Coffee_Dropped?   )   <-- Chance (oval)
        (  P(drop|get) = 0.5  )
                 |
                 |  (dashed = info arc, observed before deciding)
                 v
        +------------------+
        |    Clean_up?     |   <-- Decision (rectangle)
        |     Y / N        |
        +--------+---------+
                 |
                 v
              <  Utility  >       <-- Utility (diamond)
                 ^
                 |
        (also arrows from Get_Coffee and Coffee_Dropped point to Utility)
```

**Edge list (write all 5 arrows):**

| From | To | Type |
|------|-----|------|
| Get_Coffee | Coffee_Dropped | solid (causal) |
| Coffee_Dropped | Clean_up | **dashed** (info arc — Clean_up made after observing Drop) |
| Get_Coffee | Utility | solid |
| Coffee_Dropped | Utility | solid |
| Clean_up | Utility | solid |

**Drawing rules to recite:**

- **Chance node** = oval, label inside (e.g., "Drop?")
- **Decision node** = rectangle, label inside (e.g., "Get_Coffee?")
- **Utility node** = diamond, label "Utility" inside
- **Solid arrow** = causal influence
- **Dashed arrow** = information arc (chance value observed BEFORE downstream decision)

**Why the dashed arrow matters:** John observes whether the coffee dropped before deciding to clean up. So Clean_up is a **conditional decision** (different action for each Drop outcome). This is what allows the "nested optimal" calculation in part (c).

### (b) [6 marks] Should clean up if dropped / didn't drop / didn't get coffee?

Compare the two utility entries for each scenario:

| Scenario | Clean = No | Clean = Yes | Decision |
|----------|------------|-------------|----------|
| Got coffee, dropped | -100 | -120 | **Don't clean** |
| Got coffee, no drop | 80 | -30 | **Don't clean** |
| Didn't get coffee | 0 | -20 | **Don't clean** |

**In all 3 scenarios: don't clean up.**

### (c) [9 marks] Should John get coffee?

**EU(get_coffee = Yes):**
- P(drop)=0.5: best of (clean=Y: -120) vs (clean=N: -100) → max = **-100**.
- P(no drop)=0.5: best of (clean=Y: -30) vs (clean=N: 80) → max = **80**.
- EU(Yes) = 0.5 · (-100) + 0.5 · 80 = -50 + 40 = **-10**.

**EU(get_coffee = No):**
- No drop possible. Best of (clean=Y: -20) vs (clean=N: 0) → max = **0**.
- EU(No) = **0**.

**EU(No) = 0 > EU(Yes) = -10 → John should NOT get coffee.**

---

# Drill 2 — AY1819 Q2 Coffee-Robot (same template, different numbers)

## The problem

Robot decides whether or not to get coffee for owner. Drop probability = **0.4**. If dropped, option to clean up.

**Utility table:**

| Get coffee | Dropped | Clean up | Utility |
|------------|---------|----------|---------|
| No | No | No | 0 |
| No | No | Yes | 20 |
| Yes | No | No | 100 |
| Yes | No | Yes | -50 |
| Yes | Yes | No | -100 |
| Yes | Yes | Yes | -50 |

## Worked answer

### (a) Same as Drill 1 (3 node types + same network)

### (b) Should clean up?

| Scenario | Clean=No | Clean=Yes | Decision |
|----------|----------|-----------|----------|
| Got coffee, dropped | -100 | -50 | **Clean ✓** |
| Got coffee, no drop | 100 | -50 | **Don't clean** |
| Didn't get coffee | 0 | 20 | **Clean ✓** (interesting variant) |

**Note:** in this version, cleaning is preferred in 2/3 scenarios — utility table direction is different from AY2324.

### (c) Should robot get coffee?

**EU(get_coffee = Yes):**
- P(drop)=0.4: best of (-50, -100) → **-50** (clean).
- P(no drop)=0.6: best of (100, -50) → **100**.
- EU(Yes) = 0.4 · (-50) + 0.6 · 100 = -20 + 60 = **40**.

**EU(get_coffee = No):**
- Best of (0, 20) → **20** (clean).
- EU(No) = **20**.

**EU(Yes) = 40 > EU(No) = 20 → Robot should get coffee.**

---

# Drill 3 — AY2021 Q2 Flat A vs B

## The problem

Choosing between two flats A and B. Flat A: cost more but bus stop nearby (P(bus)=0.5). Flat B: cheaper but value increase only with prob 0.6 (else 0.4 stays). Specific utilities depend on intermediate variables.

(Setup details vary per OCR; use as method-only drill.)

## Method skeleton

EU(buy A) = Σ_{bus_outcome} P(bus | A) · U(A, bus_outcome)
EU(buy B) = Σ_{value_increase} P(VI | B) · U(B, VI)

Compare → pick max.

---

# Drill 4 — AY2223 Q2 Flu Doctor (Bayes flavor, 25 marks)

## The problem

- Prior: P(flu) = 1/1000.
- Symptom likelihood: P(sym | flu) = 0.9; P(sym | no flu) = 0.05.
- Drug effect: 0.6 probability of shortening illness; cost = $100; benefit if shorten = $1000.

### (a) Three node types

(same as Drill 1).

### (b) Draw network

```
        (    Flu?    )                    <-- Chance (oval)
        ( P = 1/1000 )
              |
              v   (solid)
        ( Symptoms? )                     <-- Chance (oval)
        ( P(s|flu)=0.9, P(s|~flu)=0.05 )
              |
              |  (dashed = info arc, observed before deciding)
              v
        +----------------+
        |  Give_Drug?    |                <-- Decision (rectangle)
        |    Y / N       |
        +-------+--------+
                |
                v
            <  Utility  >                 <-- Utility (diamond)
                ^
                |
        (also arrow from Flu --> Utility, since flu state affects benefit)
```

**Edge list:**

- `Flu` → `Symptoms` (solid)
- `Symptoms` → `Give_Drug` (**dashed** info arc — symptoms observed before drug decision)
- `Flu` → `Utility` (solid)
- `Give_Drug` → `Utility` (solid)

**Note:** `Symptoms` is NOT directly connected to `Utility` — utility depends on whether you actually have flu and whether you took the drug, NOT on the symptoms themselves. (Symptoms only influence the decision via Bayes posterior.)

### (c) [12 marks] EU of administering / not administering, given symptoms present

**Step 1 — Bayes:** posterior P(flu | sym).

P(sym) = P(sym | flu)·P(flu) + P(sym | no flu)·P(no flu) = 0.9·(1/1000) + 0.05·(999/1000) = 0.0009 + 0.04995 = **0.05085**.

P(flu | sym) = (0.9 · 1/1000) / 0.05085 = 0.0009 / 0.05085 ≈ **0.0177** (1.77%).

P(no flu | sym) ≈ 0.9823.

**Step 2 — EU:**

EU(give drug | sym):
- If flu (P=0.0177) AND drug shortens (P=0.6): benefit $1000, cost $100 → +900.
- If flu AND drug doesn't shorten (P=0.4): cost $100 → -100.
- If no flu: cost $100 → -100.
- EU = 0.0177 · (0.6 · 900 + 0.4 · (-100)) + 0.9823 · (-100)
     = 0.0177 · (540 - 40) + 0.9823 · (-100)
     = 0.0177 · 500 - 98.23
     = 8.85 - 98.23 = **-89.38**.

EU(no drug | sym):
- If flu: 0 benefit, 0 cost → 0.
- If no flu: 0.
- EU = **0**.

### (d) [2 marks] Should doctor administer?

**EU(no drug) = 0 > EU(give drug) = -89.38 → Don't administer drug.** (Even though symptoms are present, the prior probability of flu is so low that the cost outweighs the small expected benefit.)

---

# Common pitfalls

1. **Forgetting to take max over inner decision** in nested case (clean-up decision inside coffee).
2. **Forgetting to apply Bayes** when symptoms are observed (don't use prior directly).
3. **Sign errors** in utility table — read carefully which direction is "good".
4. **Drawing network missing arrows** — esp. information arcs from chance → decision.

---

# Recall card (test once you've drilled)

- [ ] Three node types: **Chance / Decision / Utility** + their shapes
- [ ] Method: for each decision value, compute EU = Σ P(outcome | decision) · U(outcome); pick max
- [ ] Nested decision: max over inner decision, then expected over chance
- [ ] Coffee-robot AY2324 answer: EU(Yes)=-10, EU(No)=0 → **don't get coffee**
- [ ] Coffee-robot AY1819 answer: EU(Yes)=40, EU(No)=20 → **get coffee**
- [ ] Bayes inversion formula for posterior given evidence
