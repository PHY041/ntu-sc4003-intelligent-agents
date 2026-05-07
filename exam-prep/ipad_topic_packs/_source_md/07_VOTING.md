---
title: "SC4003 Pack 07 — Voting Mechanisms (5/5, 5-10 marks)"
subtitle: "Plurality + Borda + Pareto + IIA + manipulation"
geometry: margin=0.7in
fontsize: 11pt
mainfont: "Helvetica"
header-includes:
  - \usepackage{fancyhdr}
  - \pagestyle{fancy}
  - \fancyhead[L]{SC4003 Pack 07 — Voting}
  - \fancyhead[R]{\thepage}
---

# Why this pack

**Voting appears as Q3 sub-part in 5/5 papers.** AY2324 had 2 sub-parts on it (manipulation + Pareto). Likely 5-10 marks combined in 2425.

---

# The Procedures

## 1. Plurality

Each voter votes for **top candidate only**; candidate with most votes wins.

**Simple. Used in many real elections.** **Susceptible to vote-splitting + tactical voting.**

## 2. Borda count

With m candidates, each voter ranks all m candidates. Rank-i gets **(m − i)** points (1st = m−1, 2nd = m−2, …, last = 0). Sum across voters; max wins.

**Tends to pick consensus candidates.** Manipulable via "burying."

## 3. Sequential majority (with agenda)

Conduct pairwise majority votes in a fixed agenda order: A vs B → winner vs C → winner vs D → ...

**Result is agenda-dependent.** Vulnerable to Condorcet paradox (cyclic preferences → no clear winner).

## 4. Single Transferable Vote (STV) / Alternative Vote

Eliminate candidate with fewest 1st-place votes; redistribute their voters' next-preferred. Repeat until 1 candidate has majority.

**NP-hard to manipulate** (Bartholdi-Tovey-Trick) — complexity as defense.

---

# The Properties

## Pareto Property (verbatim from past papers)

If **every voter** prefers A to B, then the social ranking has A above B (A "Pareto dominates" B in voter preferences → must dominate in social ranking).

- **Plurality satisfies** Pareto.
- **Borda satisfies** Pareto.
- **Sequential majority satisfies** Pareto.

## Independence of Irrelevant Alternatives (IIA)

The social ranking of A vs B should depend ONLY on individual voter rankings of A vs B — not on any other candidate C ("irrelevant alternative").

- **Borda violates IIA** — adding/removing a 3rd candidate can flip A vs B social ordering.
- **Plurality violates IIA** — adding a similar candidate (vote-splitting) can flip outcome.

## Arrow's Impossibility Theorem

With ≥3 alternatives, no rank-aggregation rule can simultaneously satisfy:
1. Universal domain (handle any preference profile)
2. Pareto property
3. IIA
4. Non-dictatorship (no single voter determines outcome)

**∴ Some compromise is unavoidable.**

## Condorcet Winner / Paradox

- **Condorcet winner**: a candidate who would beat every other in pairwise majority.
- **Condorcet paradox**: with cyclic preferences (A>B>C / B>C>A / C>A>B), no Condorcet winner exists; sequential majority gives agenda-dependent result.

---

# Manipulation (Strategic Voting)

**Definition:** voter misrepresents true preferences to obtain a better outcome.

## Plurality manipulation

If your top candidate can't win (poll-data tells you), switch your reported top vote to your **2nd-best preference** to block your **least-preferred** candidate.

**Worked example:**
- Profile: 40% A>B>C, 35% C>B>A, 25% B>C>A.
- **Plurality (top vote only):** A=40, C=35, B=25 → **A wins**.
- The 25% B-supporters realize B can't win. If they switch their reported top vote to C (their 2nd preference), C gets 35+25=60 → **C wins**, which they prefer over A.

## Borda manipulation: "burying"

Rank a strong rival LAST to drop their score, even if not your true preference.

## Avoiding manipulation by complexity

Some voting rules (STV, Kemeny) are **NP-hard to manipulate**. Even though manipulation is theoretically possible (by Gibbard-Satterthwaite), it's computationally infeasible. Use **complexity as a barrier** (Bartholdi-Tovey-Trick framework).

---

# Worked Example — Plurality vs Borda comparison

## Profile

- 40% rank A>B>C
- 35% rank C>B>A
- 25% rank B>C>A

## Plurality (1st-place votes only)

- A: 40
- B: 25
- C: 35

→ **Plurality winner: A**

## Borda (3 candidates → points 2, 1, 0)

- A's points: 40·(2) + 35·(0) + 25·(0) = 80
- B's points: 40·(1) + 35·(1) + 25·(2) = 40 + 35 + 50 = 125
- C's points: 40·(0) + 35·(2) + 25·(1) = 0 + 70 + 25 = 95

→ **Borda winner: B**

**Insight:** B is the broadly-acceptable consensus candidate (everyone's 1st or 2nd choice) — Borda picks it. Plurality misses it because B has fewest 1st-place votes.

---

# Past-paper verbatim Q + answers

## AY2324 Q3(b) — "Explain manipulation in voting" (5 marks)

**Answer:** Manipulation (tactical voting) occurs when a voter misrepresents their true preferences to obtain a better social outcome. **Example (plurality):** if voter knows their top preference can't win, they switch their reported vote to their 2nd preference to block their least-preferred winner. **Implication:** voting rules that are manipulable can produce socially-unrepresentative outcomes if voters strategize. **Defense:** use rules that are NP-hard to manipulate (STV, Kemeny) — complexity makes manipulation computationally infeasible even when theoretically possible (Gibbard-Satterthwaite says all reasonable rules are manipulable in principle).

## AY2324 Q3(d) — "Pareto property in voting" (5 marks)

**Answer:** Pareto property: if every voter prefers A to B, then the social ranking has A above B. This is a desirable fairness property — the aggregation rule should respect unanimity. **Plurality, Borda, and sequential majority all satisfy Pareto.** Pareto is one of the four conditions in Arrow's impossibility theorem (with universal domain, IIA, non-dictatorship), which states that no rank-aggregation rule can satisfy all four simultaneously when there are ≥3 alternatives.

## AY2122 Q3(e) — "Use complexity to avoid manipulation" (5 marks)

**Answer:** Even though Gibbard-Satterthwaite shows that all reasonable voting rules with ≥3 alternatives are theoretically manipulable, we can still defend against manipulation by choosing rules where **finding the optimal manipulation is computationally hard**. Bartholdi-Tovey-Trick showed that several voting rules (Single Transferable Vote, Kemeny rule) make manipulation NP-hard. Even though a strategic voter could in principle benefit, computing the necessary lie is infeasible in practice. **This is "complexity as a defense"** — the manipulator can't actually compute the optimal manipulation in polynomial time.

## AY2223 Q3(e) — "Difference between plurality and Borda count" (5 marks)

**Answer:** **Plurality** counts only top-ranked votes; candidate with most 1st-place votes wins. **Borda** uses full preference ranking, awarding (m−1, m−2, …, 0) points by rank, summing across voters. **Key differences:** (1) Plurality ignores 2nd, 3rd, … preferences; Borda uses all rankings. (2) Plurality is susceptible to vote-splitting; Borda picks broad-consensus candidates. (3) Both are manipulable, but in different ways: plurality via swap-to-2nd-best, Borda via burying rivals. (4) Both satisfy Pareto; both violate IIA.

---

# Recall card

- [ ] Plurality formula + manipulation pattern
- [ ] Borda formula (m-1, m-2, ..., 0)
- [ ] Pareto property definition (verbatim)
- [ ] IIA definition + Borda violates it
- [ ] Arrow's impossibility 4 conditions
- [ ] Condorcet paradox example (A>B>C / B>C>A / C>A>B)
- [ ] Manipulation: tactical voting + burying
- [ ] Complexity defense: STV, Kemeny NP-hard
- [ ] Worked example: 40-35-25 profile → Plurality picks A, Borda picks B
