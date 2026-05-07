---
title: "SC4003 Pack 09 — Contract Net Protocol (4/5 papers, due back)"
subtitle: "5 stages + variants + applications"
geometry: margin=0.7in
fontsize: 11pt
mainfont: "Helvetica"
header-includes:
  - \usepackage{fancyhdr}
  - \pagestyle{fancy}
  - \fancyhead[L]{SC4003 Pack 09 — Contract Net}
  - \fancyhead[R]{\thepage}
---

# Why this pack

Contract Net (CN) appeared in **4/5 past papers** but **MISSING in AY2324** → very likely to come back in AY2425. ~5 marks per appearance.

---

# The 5 Stages (memorize verbatim)

1. **Recognition** — agent recognizes a task it cannot (or doesn't want to) perform alone (capability mismatch, resource constraint, time pressure).

2. **Announcement** — manager broadcasts task announcement to potential contractors. Includes:
   - Eligibility specification (who may bid)
   - Task description (what to do)
   - Bid specification (format of acceptable bids)
   - Expiration time (deadline)

3. **Bidding** — potential contractors evaluate the announcement. Each contractor decides whether to submit a bid (and at what cost / commitment level), or remain silent.

4. **Awarding** — manager evaluates received bids and awards contract to the best bidder. Loser bids are discarded.

5. **Expediting** — chosen contractor performs the task and reports results to the manager.

---

# Variants

## Sub-contracting

A contractor that has been awarded a task may, in turn, become a manager — decompose its received task into sub-tasks, broadcast announcements, award sub-contracts, etc.

**Benefits:**
- Hierarchical task decomposition
- Recursive problem-solving
- Scalability for complex tasks
- Natural mapping to corporate structures

## Leveled Commitment

Contracts are **breakable** for a penalty, instead of being fully binding.

**Benefits:**
- Handles dynamic environments where new high-value opportunities arise
- Either party may break contract by paying penalty
- **Total welfare can improve** even when both parties pay penalties
- Allows reactivity to changing conditions

**Trade-off:** higher transaction costs (negotiating penalties); risk of "race-to-break" if penalties are mis-set.

## Marginal cost bidding

Contractor evaluates a bid based on **marginal cost** of accepting the task:

$$\text{bid}_c(T) = \text{cost}(T \cup \text{existing}_c) - \text{cost}(\text{existing}_c)$$

Contractor with lowest marginal cost wins → globally efficient task allocation.

---

# Application Examples (memorize 2-3 for essays)

## AY1819 — Mask production line (paraphrased)

A factory needs to allocate mask-making sub-tasks among multiple production cells. Manager broadcasts: "produce 10000 masks by Friday with quality spec X." Cells bid based on capacity. Manager awards to lowest-cost bidder. Contractor reports completion or escalates if delayed.

## AY2122 — Disrupted post-pandemic supply chain

Use CN to dynamically reallocate orders among distributors. **Sub-contracting** lets a regional distributor decompose a large order. **Leveled commitment** lets contractors break a contract if a higher-priority emergency order arrives.

## AY2021 — Hospital robots

Manager (central scheduler) announces: "transfer patient from room 3 to OR." Robot fleet bids based on current location + task queue. Awarded robot performs task. Sub-contracting if robot needs help (e.g., one for patient transfer + one for equipment).

## LLM-MAS (AY2324 LLM context)

Planner LLM (manager) decomposes a complex task ("write a research paper") into sub-tasks ("literature review", "analysis", "writing"). Specialist LLMs (contractors) bid based on their tool availability. Awarded LLMs execute independently and return results.

---

# Past-paper Q + Answers

## AY2122 Q3(b) — "Main steps of Contract Net"

**Answer:** verbatim 5 stages above. Add 1-line role description: "**Manager** announces tasks and awards; **Contractor** bids and executes."

## AY1819 Q3(b) — "Benefits of leveled-commitment CN protocol"

**Answer:** Standard CN contracts are fully binding once awarded — but in dynamic environments this is suboptimal. **Leveled commitment** allows either party to break the contract by paying a pre-agreed penalty. Benefits:

1. **Handles environment dynamism** — agents can break contracts when better opportunities arise.
2. **Total welfare can improve** — even after both parties pay penalties, the overall allocation can be more efficient than enforced commitments.
3. **Risk-sharing** — both manager and contractor have an exit option if conditions change.

## AY2021 Q3(b) — "Apply CN to mask production"

**Answer:** (Apply 5 stages to mask context). Recognition: factory has a 10K mask order it cannot fulfill at one site. Announcement: broadcast task spec to all production cells. Bidding: each cell submits a bid (capacity + lead time). Awarding: factory awards to best combination of price + speed. Expediting: chosen cell produces, reports completion.

## AY2223 Q3(b) — "Sub-contracting in CN + benefit"

**Answer:** Sub-contracting allows an awarded contractor to itself become a manager — decomposing the received task into sub-tasks and announcing them to a sub-network of contractors. Recursive application of the CN protocol enables **hierarchical task decomposition**, naturally mapping to nested organizational structures and allowing complex tasks to be broken into manageable units.

---

# Recall card

- [ ] **5 stages: Recognition → Announcement → Bidding → Awarding → Expediting**
- [ ] Roles: Manager / Contractor
- [ ] Sub-contracting: contractor becomes manager; recursive decomposition
- [ ] Leveled commitment: contracts breakable for penalty; handles dynamism
- [ ] Marginal cost bidding: lowest marginal cost wins → efficient
- [ ] 2-3 application examples (mask line / supply chain / hospital robots / LLM-MAS)

---

# Bonus — Task sharing vs Result sharing

| | Task sharing | Result sharing |
|---|---|---|
| Mechanism | Contract Net | Blackboard / Subscribe-notify |
| Direction | Tasks distributed downward | Partial results pushed |
| Coordination | Negotiation via bidding | Shared workspace / pub-sub |

This contrast often appears as a comparison sub-part.

---

# Cooperative Distributed Problem Solving (CDPS)

3 stages (memorize):

1. **Problem decomposition** — break the complex problem into sub-problems.
2. **Sub-problem solution** — solve each sub-problem (often independently).
3. **Answer synthesis** — combine sub-solutions into the final answer.

(CN is one mechanism that implements task sharing within CDPS.)
