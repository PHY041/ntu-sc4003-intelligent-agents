---
title: "SC4003 Pack 06 — Auctions (5/5 every year, 5 marks)"
subtitle: "Vickrey + 1st-price + 3rd-price + VCG truthfulness"
geometry: margin=0.7in
fontsize: 11pt
mainfont: "Helvetica"
header-includes:
  - \usepackage{fancyhdr}
  - \pagestyle{fancy}
  - \fancyhead[L]{SC4003 Pack 06 — Auctions}
  - \fancyhead[R]{\thepage}
---

# Why this pack

**Auction truthfulness sub-part appears in 5/5 past papers** as Q3 sub-part (~5 marks). Different auction types rotate (1st-price / Vickrey / 3rd-price / combinatorial).

---

# The 4-Auction Comparison Table (memorize)

| Auction | Open / Sealed | Direction | Pays | Truthful? |
|---------|---------------|-----------|------|-----------|
| **English** | Open | Ascending | Final highest bid | Weakly truthful (private values) |
| **Dutch** | Open | Descending | Bid at which bidder accepts | NO (strategic equivalence to FPSB) |
| **First-price sealed-bid (FPSB)** | Sealed | — | Own bid (highest) | **NO** — incentive to shade bid below true value |
| **Vickrey (second-price sealed-bid)** | Sealed | — | **Second-highest** bid | **YES** — bid true value is weakly dominant |
| **Third-price sealed-bid** | Sealed | — | **Third-highest** bid | **NO** — overbidding can strictly improve payoff |
| **VCG / combinatorial** | Sealed | — | Externality on others | **YES** — incentive-compatible for bundles |

---

# 1. Vickrey Truthfulness Proof (5 marks)

## Question (likely format)

"Why is the Vickrey (second-price sealed-bid) auction truthful?"

## Answer (3-case analysis on bid `b` vs true value `v`)

Bidding **b = v** is a **weakly dominant strategy**:

### Case b > v (overbid)

- If you'd already win at b=v, no change.
- If you newly win because of overbid AND the 2nd-highest bid > v: you pay 2nd-highest > v → utility = v − 2nd-highest < 0 (LOSS).
- Truthful bid (b=v) would have given utility = 0 (didn't win).
- **Strictly worse.**

### Case b < v (underbid)

- If you'd already lose at b=v, no change.
- If you newly lose because of underbid AND 2nd-highest is in [b, v): you forgo positive utility (= v − 2nd-highest > 0).
- **Strictly worse.**

### Case b = v (truthful)

- Always at least as good as alternatives.
- Sometimes strictly better.

**∴ b = v weakly dominates → Vickrey is truthful (truth-telling is a weakly dominant strategy).**

---

# 2. First-Price Sealed-Bid Non-Truthfulness (5 marks)

## Question (AY1819 Q3(c))

"Why is the first-price auction NOT truthful?"

## Answer

**FPSB is NOT truthful** because bidding the true value v always yields utility = 0 (you pay exactly your value), while bidding less than v can yield positive utility.

**Optimal bid strategy:** Bid b* = E[2nd-highest competing bid | I'm highest] < v. This is bid shading. The optimal shade depends on:
- Number of bidders (more competitors → bid closer to v).
- Distribution of others' values.

**Counter-example:** Two bidders, true values v₁ = 10, v₂ = 8. With truthful bidding, bidder 1 wins at price 10, utility = 0. With strategic bid b₁ = 9, bidder 1 still wins (since 9 > 8) but pays only 9, utility = 1 > 0.

**∴ Truth-telling is not a dominant strategy in FPSB.**

---

# 3. Third-Price Auction Non-Truthfulness ★★★ (5 marks)

## Question (AY2021 Q3(c) → AY2324 Q3(c) verbatim)

"Consider a third-price auction where the winner submits the highest bid but pays the third-highest bid. Is the third-price auction truthful? Explain why."

## Answer (memorize this counter-example)

**No, third-price auctions are NOT truthful.**

**Counter-example:** Suppose your true value v = 10, and other agents bid 12 and 8.

| Strategy | Outcome | Utility |
|----------|---------|---------|
| Truthful (b=10) | You lose (12 > 10 wins) | 0 |
| Strategic (b=13) | You win (13 > 12 > 8), pay 3rd-highest = 8 | 10 − 8 = **2 > 0** |

**Intuition:** In the third-price auction, the price you pay (3rd-highest) is **decoupled from the bid that just-loses to you** (2nd-highest = 12). So you can overbid arbitrarily without affecting your payment, as long as you stay above the 2nd-highest. **Overbidding strictly improves payoff** when you would otherwise lose to a competitor whose bid is just above your true value.

**∴ Truth-telling is not a dominant strategy.**

---

# 4. VCG / Combinatorial Auction (5 marks if asked)

## Question template (e.g., AY2223 Q3(c))

"Can we apply Vickrey to combinatorial auctions / bundles? Explain."

## Answer

**Yes — VCG (Vickrey-Clarke-Groves) generalizes Vickrey to combinatorial auctions:**

- **Allocation:** select the bundle assignment that maximizes total reported value.
- **Payment for winner i:** equals the **externality** that i imposes on others = (welfare of others if i were absent) − (welfare of others given i's allocation).

**Properties:**
- **Truthful:** reporting true valuations is a (weakly) dominant strategy. Each winner's payment is independent of their own bid (only depends on others' bids) — so they can't improve payoff by shading.
- **Allocatively efficient:** the allocation maximizes total welfare.

**Practical issues:**
- **Winner Determination Problem (WDP) is NP-hard** — finding the optimal allocation over all possible bundle assignments is computationally intractable for large auctions.
- **Low revenue:** VCG can yield low revenue compared to other auctions in some settings.
- **Counter-intuitive monotonicity:** adding a bidder can sometimes lower the seller's revenue.

---

# Quick-recall card

- [ ] 4-auction table (English / Dutch / FPSB / Vickrey)
- [ ] Vickrey truthfulness 3-case proof (b>v, b<v, b=v)
- [ ] FPSB shading: b* = E[2nd-highest | I'm highest] < v
- [ ] **Third-price counter-example: v=10, others (12, 8); strategic bid 13 → utility 2**
- [ ] VCG = Vickrey for bundles; pays externality; NP-hard WDP
- [ ] Revenue Equivalence Theorem: under symmetric IPV, all 4 standard auctions yield same expected revenue
