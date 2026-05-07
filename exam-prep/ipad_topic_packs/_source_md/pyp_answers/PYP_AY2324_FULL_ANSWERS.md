---
title: "SC4003 — AY2324 Past Year Paper (with Model Answers)"
subtitle: "Most recent paper — strongest signal for AY2425. Self-check after cold mock."
geometry: margin=0.7in
fontsize: 11pt
mainfont: "Helvetica"
header-includes:
  - \usepackage{xcolor}
  - \usepackage{fancyhdr}
  - \pagestyle{fancy}
  - \fancyhead[L]{SC4003 AY2324 — Model Answers}
  - \fancyhead[R]{\thepage}
---

# Instructions

- **DO NOT READ until you've attempted the cold mock.** Open this AFTER you finish your 2-hour mock attempt.
- After mock, use this to self-grade. Mark every sub-part: **full marks / partial / wrong**.
- Identify weak topics → revisit corresponding pack:
  - Q1 weak → Pack 01 (verbatim) + Pack 10 (Q1 grab-bag) + Pack 04 (MDP discount factor)
  - Q2 weak → Pack 03 (decision networks)
  - Q3(a) weak → Pack 05 (MAS application essay)
  - Q3(b)(d) weak → Pack 07 (voting)
  - Q3(c) weak → Pack 06 (auctions)
  - Q3(e) weak → Pack 08 (Shapley / coalitions)
  - Q4 weak → Pack 02 (game theory drill)

**Total marks: 100. Time: 2 hours. Target: 85+/100.**

---

# Question 1 (25 marks) — Conceptual

## Q1(a) [10 marks] — Agent Control Loop

**Question (verbatim):**
> "Clearly list the 5 steps of the Agent Control Loop."

**Model Answer:**

The 5 steps of the Agent Control Loop are:

1. **Observe the world** — perceive the environment via the perception function: `see: E → Per`, producing a percept from the current environment state.
2. **Update internal state** (belief revision) — apply the belief revision function: `B := brf(B, percept)`, where `B` is the agent's set of current beliefs.
3. **Generate options** (deliberation) — derive a set of possible desires/goals: `D := options(B, I)`, where `I` is the current intentions.
4. **Filter intentions** — commit to a subset of desires as intentions: `I := filter(B, D, I)`.
5. **Plan and execute** — generate a plan for the chosen intentions and act on it: `π := plan(B, I)`; then `execute(π)`.

The loop then returns to Step 1.

**Marking hints:**
- All 5 names + correct order = **10 marks**.
- Function notation (`brf`, `options`, `filter`, `plan`) is bonus clarity — strongly recommended.
- **Common mistake:** skipping the option-generation step (3) or merging filter and plan into one.
- **Verbatim repeat from AY2021 Q1(c)** — a guaranteed 10 marks if you've memorised it.

**Time target:** 5 min.

---

## Q1(b) [7 marks] — MDP Discount Factor

**Question (verbatim):**
> "When calculating the utility of a state sequence in Markov Decision Processes (MDP), why is it necessary to include a discount factor? What will be the effect if the discount factor is set higher or lower, respectively?"

**Model Answer:**

**Why a discount factor γ ∈ (0, 1) is needed (3 reasons):**

1. **Bounded utility.** Without discounting, the infinite sum Σₜ R(sₜ) over an infinite horizon could be unbounded in non-terminating MDPs. With γ < 1, the geometric series gives `Σₜ γᵗ R(sₜ) ≤ R_max / (1 − γ)`, which is finite — the value function is well-defined.

2. **Algorithm convergence.** Both value iteration and policy iteration rely on γ < 1 to satisfy the Bellman contraction-mapping condition (contraction factor γ). With γ = 1 the iteration may not converge.

3. **Models preference for immediate rewards.** A reward now is preferred to the same reward in the distant future, reflecting time value, uncertainty about the future, and finite agent lifespan.

**Effect when γ is higher (closer to 1):**

- Agent becomes more **far-sighted** — values distant future rewards almost as much as immediate ones.
- Optimal policies favor strategies that delay reward for larger long-term payoff.
- **Slower convergence** of value/policy iteration (smaller contraction factor).
- Numerical risk: utility magnitudes blow up as γ → 1.

**Effect when γ is lower (closer to 0):**

- Agent becomes more **myopic / greedy** — only immediate reward matters.
- Policies favor actions that maximize R(s) right now, ignoring downstream consequences.
- **Faster convergence.**
- Risk: agent takes locally-greedy actions that lead to globally bad states.

**Marking hints:**
- 3 reasons for γ < 1 = ~3 marks (1 mark each).
- "Higher γ → far-sighted, slower convergence" = ~2 marks.
- "Lower γ → myopic, faster convergence" = ~2 marks.
- **Bonus phrase:** mention "contraction mapping" or the explicit bound `R_max / (1−γ)` for full marks.

**Time target:** 5 min.

---

## Q1(c) [4 marks] — "Social" Property + 5 Trends

**Question (verbatim):**
> "One of the properties that an intelligent agent needs to have is 'social'. What does this property mean? Which of the five trends in the history of computing has made this property possible?"

**Model Answer:**

**Social property:** the ability of an agent to **interact with other agents (and possibly humans) via an agent-communication language** to **cooperate, coordinate, and negotiate** in pursuit of goals it cannot achieve alone.

**Enabling trend: Interconnection** — computers have become ubiquitously networked, so agents can find and communicate with each other across machines.

**(For completeness — the 5 trends:)** Ubiquity · **Interconnection** · Intelligence · Delegation · Human-orientation.

**Marking hints:**
- Definition (cooperate/coordinate/negotiate) = 2 marks.
- Naming **Interconnection** = 1 mark.
- Listing all 5 trends (showing you know the set) = 1 mark.
- **Verbatim repeat from AY1819 Q1(b).** Don't lose marks here.

**Time target:** 2 min.

---

## Q1(d) [4 marks] — MAS Objection: "Isn't It Just Social Science?"

**Question (verbatim):**
> "The question 'Isn't it all just Social Science?' is an objection to the multi-agent system field. Provide arguments against this objection."

**Model Answer:**

Three counter-arguments:

1. **MAS engineers computational systems with concrete protocols.** Whereas social science *describes* human behaviour, MAS *designs* system behaviour with formal mechanisms — Contract Net, Vickrey/VCG auctions, Shapley value, mechanism design. These are protocols implemented in code, not theories of human society.

2. **MAS deals with algorithmic complexity.** MAS analyses computational complexity of multi-agent problems — e.g., NP-hardness of voting manipulation (Bartholdi-Tovey-Trick), the exponential search space of coalition structure generation. Social science does not engage with computational tractability.

3. **Cross-fertilization, not subsumption.** Artificial agent societies need not mirror human ones. MAS designs interaction protocols for AI-AI and AI-human settings, often with formal guarantees (truthfulness, individual rationality, Pareto efficiency) that human societies don't even ask for.

**Marking hints:**
- Each of 3 distinct arguments = ~1.3 marks.
- **Concrete examples** (Contract Net / Vickrey / Shapley, NP-hardness) push you to full marks.
- **Verbatim repeat from AY2021 Q1(a).**
- **Common mistake:** giving only 1-2 vague arguments. Give 3 named, distinct points.

**Time target:** 2 min.

---

# Question 2 (25 marks) — Decision Network: Coffee Robot

**Setup (verbatim):**
> John needs to decide whether or not to get coffee for his friend Jenny. Because the floor is slippery, there is a probability of **0.5** that John will drop the coffee when he gets the coffee. If John has dropped the coffee, he has the option to clean up the floor.

**Utility table (Table Q2):**

| Get coffee | Coffee dropped | Clean up | Utility |
|------------|----------------|----------|---------|
| No  | No  | No  | 0    |
| No  | No  | Yes | -20  |
| Yes | No  | No  | 80   |
| Yes | No  | Yes | -30  |
| Yes | Yes | No  | -100 |
| Yes | Yes | Yes | -120 |

---

## Q2(a) [10 marks] — Three Node Types + Draw Decision Network

**Model Answer:**

**The three node types in a decision network:**

1. **Chance node** (drawn as an **oval / ellipse**) — represents a random variable with a conditional probability table (CPT). Here: `Coffee_Dropped` with P(drop | get_coffee = Yes) = 0.5.

2. **Decision node** (drawn as a **rectangle**) — represents the agent's controllable choice. Here: `Get_Coffee?` (Yes/No) and `Clean_Up?` (Yes/No).

3. **Utility node** (drawn as a **diamond**) — represents the utility as a deterministic function of its parents (the table above). Here: a single `Utility` node.

**Decision network diagram:**

```
       +------------------+
       |   Get_Coffee?    |   <-- Decision (rectangle)
       |     Y / N        |
       +--------+---------+
                |
                v   (solid arrow — causal)
       (   Coffee_Dropped?   )   <-- Chance (oval)
       (  P(drop|Yes) = 0.5  )
                |
                | (dashed arrow = INFORMATION arc:
                |  observed before deciding clean-up)
                v
       +------------------+
       |    Clean_Up?     |   <-- Decision (rectangle)
       |     Y / N        |
       +--------+---------+
                |
                v
            <  Utility  >          <-- Utility (diamond)
                ^   ^
                |   |
        (also solid arrows from
         Get_Coffee and Coffee_Dropped
         pointing into Utility)
```

**Edge list (5 arrows total):**

| From | To | Type |
|------|----|------|
| `Get_Coffee` | `Coffee_Dropped` | Solid (causal) |
| `Coffee_Dropped` | `Clean_Up` | **Dashed** (information arc) |
| `Get_Coffee` | `Utility` | Solid |
| `Coffee_Dropped` | `Utility` | Solid |
| `Clean_Up` | `Utility` | Solid |

**Why the dashed information arc matters:** John observes whether the coffee dropped *before* deciding whether to clean. So `Clean_Up` is a **conditional decision** — different action for each `Coffee_Dropped` outcome. This is what enables the nested optimization in part (c).

**Marking hints:**
- 3 node types + their shapes (oval / rectangle / diamond) = ~3 marks.
- 1-line definition of each = ~3 marks.
- Correctly drawn network with all 5 edges = ~3 marks.
- **Information arc (dashed) from `Coffee_Dropped` to `Clean_Up`** = 1 mark — easy to miss.
- **Common mistake:** drawing only one decision node (forgetting `Clean_Up` is also a decision).

**Time target:** 8 min.

---

## Q2(b) [6 marks] — Should John Clean Up?

**Question:**
- (i) If John gets coffee and drops it, should he clean up?
- (ii) If John gets coffee but does not drop it, should he clean up?
- (iii) If John does not get coffee, should he clean up?

**Model Answer:**

For each scenario, compare the two utility entries directly (clean = No vs clean = Yes) and pick the higher utility.

| Scenario | U(Clean = No) | U(Clean = Yes) | Decision |
|----------|---------------|----------------|----------|
| (i) Got coffee, **dropped** | -100 | -120 | **Don't clean** (-100 > -120) |
| (ii) Got coffee, **no drop** | 80 | -30 | **Don't clean** (80 > -30) |
| (iii) **Didn't get coffee** | 0 | -20 | **Don't clean** (0 > -20) |

**Conclusion: in all three scenarios, John should NOT clean up.**

**Marking hints:**
- Each scenario correctly answered = 2 marks (3 × 2 = 6).
- Show the comparison explicitly (don't just state the answer).
- **Common mistake:** misreading utility table direction (which row corresponds to which scenario).

**Time target:** 3 min.

---

## Q2(c) [9 marks] — Should John Get Coffee? Show All Steps

**Model Answer:**

We compute the **expected utility** of each top-level decision (`Get_Coffee = Yes` vs `Get_Coffee = No`), where for each value of the chance variable we **maximize** over the inner `Clean_Up` decision (because it's observed before deciding).

### Step 1 — EU(Get_Coffee = Yes)

Branch on `Coffee_Dropped`:

- **If coffee dropped** (P = 0.5):
  - Best clean-up choice from part (b)(i): **Don't clean** → utility = **-100**.

- **If coffee NOT dropped** (P = 0.5):
  - Best clean-up choice from part (b)(ii): **Don't clean** → utility = **80**.

$$
EU(\text{Yes}) = 0.5 \times (-100) + 0.5 \times 80 = -50 + 40 = \boxed{-10}
$$

### Step 2 — EU(Get_Coffee = No)

If John doesn't get coffee, there is no drop possibility. From part (b)(iii), best clean-up choice: **Don't clean** → utility = **0**.

$$
EU(\text{No}) = \boxed{0}
$$

### Step 3 — Compare

$$
EU(\text{No}) = 0 \;\; > \;\; EU(\text{Yes}) = -10
$$

**Conclusion: John should NOT get coffee for Jenny.**

**Marking hints:**
- Correct branching on `Coffee_Dropped` for the Yes case = ~2 marks.
- Correctly using the **maximum** over `Clean_Up` (the nested optimal pattern) = ~2 marks.
- Numerical EU(Yes) = -10 = ~2 marks.
- Numerical EU(No) = 0 = ~1 mark.
- Final conclusion with comparison = ~2 marks.
- **Common mistake 1:** forgetting to take the max over the inner clean-up decision.
- **Common mistake 2:** computing a simple weighted average of all 4 utility entries without optimizing inner decision (gives wrong answer).

**Time target:** 6 min.

---

# Question 3 (25 marks) — Multi-Agent Topics

## Q3(a) [6 marks] — LLM-Powered MAS

**Question (verbatim):**
> "Building agents with LLM (large language model) is now a very hot area in AI. In an LLM-powered autonomous agent system, LLM functions as an agent's brain, complemented by several key components such as planning, memory and tool use. List and briefly explain at least three key ideas we discussed in the course which can be used to build a successful LLM-powered multi-agent system."

**Model Answer:**

Four key MAS ideas from the course can be applied:

### 1. Communication via shared ontology + structured tool-calling

LLM agents naturally produce free-form text, but a successful multi-agent system needs a **shared communication format** (the analogue of FIPA-ACL / KQML). In practice this is achieved by **function-calling JSON schemas** (OpenAI tool API, Anthropic MCP), which give all agents a common ontology of intents, parameters, and types. This ensures interoperability so that one LLM agent's output can be reliably consumed by another.

### 2. Negotiation / task decomposition via Contract Net

A **manager LLM** decomposes a complex task and broadcasts sub-task announcements; **contractor LLMs** evaluate based on their own tool capabilities and submit bids; the manager awards each sub-task to the best bidder; the contractor executes and returns results. This 5-stage protocol (Recognition → Announcement → Bidding → Awarding → Expediting) gives hierarchical, scalable task decomposition — the pattern used by AutoGen, LangGraph hierarchical agents, and MetaGPT.

### 3. Role specialization (heterogeneous agents)

Different LLM agents are instantiated with different system prompts, tools, and memory: **planner / executor / critic / memory-keeper** — mirroring the deliberative + reactive split from agent architectures. Each role has its own context window and toolset. (e.g., MetaGPT roles: Product Manager / Architect / Engineer / QA.) Specialization both reduces context-window pressure and lets you tune each role independently.

### 4. Memory + reflection (belief revision)

Persistent state across turns mirrors the classical agent **belief revision function** `brf(B, percept)`. **Long-term memory** (vector stores) + **short-term memory** (context window) keep the agent rational across long-horizon tasks. A **reflection loop** — review previous outputs and self-correct — leverages the same intuition as policy improvement in MDP, and is what distinguishes an "agent" from a stateless LLM call.

**Marking hints:**
- 3-4 distinct ideas with clear MAS-course terminology = full marks.
- **Bonus phrasing:** explicitly link each idea to a course concept (FIPA-ACL, Contract Net, deliberative/reactive, brf).
- **Red flag if missing:** generic answers about "prompt engineering" or "RAG" without MAS-course concepts will lose marks — Bo An wants you to apply *course content* to LLMs, not the reverse.
- ~1.5 marks per idea × 4 = 6 marks.

**Time target:** 6 min.

---

## Q3(b) [5 marks] — Manipulation in Voting

**Question (verbatim):**
> "A few major countries will run presidential election (voting) this year. Explain the concept of manipulation in voting."

**Model Answer:**

**Definition.** Manipulation (also called **tactical voting** or **strategic voting**) occurs when a voter **misrepresents their true preferences** in order to obtain a social outcome they prefer over the outcome that would result from sincere voting.

**Concrete plurality example.** Consider 3 candidates A, B, C and a voter whose true preference is **B > C > A**. If polls show that B has no chance of winning, but C and A are tied, this voter can sincerely vote B (B still loses; A might win — their worst case) or **strategically vote C** (their 2nd preference) — pushing C to win and avoiding their worst outcome A.

**Borda-count example.** Under Borda, voters can manipulate by **"burying"** — ranking a strong rival LAST to drop that rival's score, even when the rival is not actually their least-preferred candidate.

**Theoretical importance — Gibbard-Satterthwaite Theorem:** any non-dictatorial voting rule with ≥ 3 alternatives is **manipulable in principle** — there is no perfectly strategy-proof voting rule.

**Defense via complexity (Bartholdi-Tovey-Trick):** even though manipulation is theoretically possible, some voting rules (e.g., **Single Transferable Vote**, **Kemeny rule**) make computing the optimal manipulation **NP-hard**. Complexity acts as a practical barrier even when full strategy-proofness is unattainable.

**Marking hints:**
- Clear definition (misrepresenting preferences for a better outcome) = 2 marks.
- A worked example (plurality swap or Borda burying) = 1.5 marks.
- Mentioning **Gibbard-Satterthwaite** (all reasonable rules manipulable) = 1 mark.
- Mentioning **complexity defense** (STV / Kemeny NP-hard) = 0.5 mark — bonus for full marks.

**Time target:** 4 min.

---

## Q3(c) [5 marks] — Third-Price Auction Truthfulness

**Question (verbatim):**
> "Consider a third-price auction where the winner is the bidder who submits the highest bid, but he/she only pays the third highest bid. Is the third-price auction truthful? Explain why."

**Model Answer:**

**No — the third-price auction is NOT truthful** (truth-telling is not a dominant strategy).

**Counter-example.** Suppose your true value is **v = 10**, and the other agents bid **12** and **8**.

| Strategy | Outcome | Payment | Utility |
|----------|---------|---------|---------|
| **Truthful bid b = 10** | You lose (12 wins) | — | **0** |
| **Strategic bid b = 13** | You win (highest) | 3rd-highest = **8** | 10 − 8 = **+2** |

By **overbidding** above your true value, you can sometimes win at a price (the 3rd-highest bid = 8) that is *strictly less than your value* — earning positive utility — whereas honestly bidding would have lost the auction outright.

**Why the incentive breaks:** in the third-price auction, the price you pay (the 3rd-highest bid) is **decoupled from the second-highest bid that just beat you**. So overbidding doesn't risk paying too much for the item: winning costs you only the 3rd-highest, which is cheap. This destroys the truth-telling incentive that Vickrey (2nd-price) auctions enjoy.

**Therefore truth-telling is not a dominant strategy** — there exist scenarios where bidding > v strictly improves utility.

**Marking hints:**
- Clear "No" with reason = 1 mark.
- Worked counter-example with specific numbers (v=10, bids 12 and 8) = 3 marks.
- Comparison-table or step-by-step utility computation = 1 mark.
- **Bonus:** mention that the price paid is decoupled from the bid that just beats yours — that's the structural reason. Bo An's review explicitly red-flags this point.
- **Verbatim repeat from AY2021 Q3(c).**

**Time target:** 4 min.

---

## Q3(d) [5 marks] — Pareto Property in Voting

**Question (verbatim):**
> "One desirable property of a good voting mechanism is Pareto property. Explain the meaning of Pareto property."

**Model Answer:**

**Pareto property (definition):** if **every** voter prefers candidate A to candidate B, then the social ranking produced by the voting rule must place A above B.

In other words: the voting rule must **respect unanimity**. If the entire electorate agrees that A is better than B, the social outcome must reflect that agreement.

**Why it matters.** Pareto property is one of the four conditions in **Arrow's Impossibility Theorem**, which states that no rank-aggregation rule with ≥ 3 alternatives can simultaneously satisfy:

1. **Universal domain** — handles every possible preference profile.
2. **Pareto property** — respects unanimity (this property).
3. **Independence of Irrelevant Alternatives (IIA)** — social ranking of A vs B depends only on individual rankings of A vs B.
4. **Non-dictatorship** — no single voter dictates the outcome.

So Pareto is a *minimum* fairness requirement; any reasonable voting rule must satisfy it.

**Which rules satisfy Pareto:**

- **Plurality** ✓ satisfies Pareto.
- **Borda count** ✓ satisfies Pareto.
- **Sequential majority** ✓ satisfies Pareto.

(But all three **violate IIA** — Arrow's theorem manifested.)

**Marking hints:**
- Clear definition (everyone prefers A → social ranking A > B) = 2 marks.
- Connection to **Arrow's impossibility theorem** + naming the 4 conditions = 2 marks.
- Mentioning that plurality and Borda satisfy Pareto = 1 mark.
- **Bonus phrasing:** "respects unanimity" — short, memorable, full marks.

**Time target:** 4 min.

---

## Q3(e) [4 marks] — Shapley Value for Data Pricing

**Question (verbatim):**
> "Data pricing is to price data as an asset to promote the healthy development of data sharing, exchange, and reuse. Can Shapley value be applied for data pricing? Explain why."

**Model Answer:**

**Yes — the Shapley value is well-suited to data pricing in collaborative settings.** The argument has three parts: model the problem as a coalitional game, apply the Shapley formula, and verify each axiom maps naturally to a desirable data-pricing property.

### Modeling

Treat each data contributor as a **player** in a coalitional game `⟨N, v⟩`:

- **N** = set of data contributors.
- **v(S)** = utility of a model trained on data subset `S` (e.g., predictive accuracy, expected revenue, log-likelihood).
- **φᵢ(v)** = the Shapley value of contributor `i` = average marginal contribution to model utility across all possible orderings of contributors. This is the **fair payment** to contributor `i`.

### Why the 4 Shapley axioms map naturally to data pricing

1. **Efficiency** (Σᵢ φᵢ = v(N)): the total payment exactly equals the total value generated — no money is created or lost. The data marketplace is **budget-balanced**.

2. **Symmetry**: two contributors who add identical marginal value to every coalition receive equal payment. Two equally-useful datasets get equal price — **interchangeable contributors are paid equally**.

3. **Dummy / Null player**: a contributor whose data adds no marginal value to any coalition is paid 0. **No free riders** — junk data gets no payment.

4. **Additivity (Linearity)**: if a contributor's data is reused across two independent models with utility functions `v` and `w`, the payment splits linearly: `φᵢ(v + w) = φᵢ(v) + φᵢ(w)`. **Composable across reuse** — reuse-aware pricing follows naturally.

### Practical caveats

- **Computational cost:** Shapley sums over all `2^|N|` subsets — exponential in the number of contributors. Real systems use **Monte Carlo sampling** of permutations (e.g., Data Shapley, KNN-Shapley) for tractable approximation.
- **Strategic considerations:** Shapley assumes truthful reporting of data; in adversarial settings (a contributor injecting fake data to inflate marginal contribution) you may need to combine Shapley with truthful-mechanism design (VCG-style payments).

**Real-world deployments:** federated-learning compensation, data marketplaces (Truthful Data Shapley, Beta Shapley), and ML feature attribution (SHAP) all build on this foundation.

**Marking hints:**
- Clear "Yes" + modeling step (data contributor = player; v(S) = utility from subset) = 1.5 marks.
- Mapping each axiom (Efficiency / Symmetry / Dummy / Additivity) to a data-pricing property = 2 marks.
- Mentioning **computational cost** + Monte Carlo sampling = 0.5 mark — bonus for full marks.
- **Bo An red flag:** explicitly naming each axiom by its course-standard name. Generic "Shapley is fair" answers will be marked down.

**Time target:** 4 min.

---

# Question 4 (25 marks) — Game Theory Matrices

**Setup.** Two payoff matrices. First number = row player A's payoff; second = column player B's payoff.

### Payoff Matrix 1 (Table Q4a)

|              | B: left   | B: right |
|--------------|-----------|----------|
| **A: up**    | (-2, -1)  | (2, 0)   |
| **A: down**  | (-1, 0)   | (1, -1)  |

### Payoff Matrix 2 (Table Q4b)

|              | B: left   | B: right |
|--------------|-----------|----------|
| **A: up**    | (0, -2)   | (-1, 0)  |
| **A: down**  | (-2, 1)   | (0, -1)  |

---

## Q4(a) [5 marks] — Dominant Strategies

**Method.** A strategy `s` weakly dominates `s'` for player X iff X's payoff under `s` is ≥ payoff under `s'` for **every** opponent strategy, with strict inequality for at least one.

### Matrix 1

**Row player A** — compare row `up` vs row `down`:

- At B = left: A(up) = -2 vs A(down) = -1 → `down` is better.
- At B = right: A(up) = 2 vs A(down) = 1 → `up` is better.

The best row depends on B's choice → **A has no dominant strategy in Matrix 1.**

**Column player B** — compare col `left` vs col `right`:

- At A = up: B(left) = -1 vs B(right) = 0 → `right` is better.
- At A = down: B(left) = 0 vs B(right) = -1 → `left` is better.

Inconsistent → **B has no dominant strategy in Matrix 1.**

### Matrix 2

**Row player A:**

- At B = left: A(up) = 0 vs A(down) = -2 → `up` is better.
- At B = right: A(up) = -1 vs A(down) = 0 → `down` is better.

Inconsistent → **A has no dominant strategy in Matrix 2.**

**Column player B:**

- At A = up: B(left) = -2 vs B(right) = 0 → `right` is better.
- At A = down: B(left) = 1 vs B(right) = -1 → `left` is better.

Inconsistent → **B has no dominant strategy in Matrix 2.**

**Summary: Neither player has a dominant strategy in either matrix.**

**Marking hints:**
- Each matrix carefully analyzed for both players (4 analyses total) = 4 marks.
- Stating "no dominant strategy" with the inconsistency reason = 1 mark.
- **Common mistake:** stopping after only checking the row player; you must check both A and B.

**Time target:** 4 min.

---

## Q4(b) [8 marks] — Nash Equilibria

**Method.** Cell `(s_A, s_B)` is a (pure-strategy) Nash equilibrium iff **neither player can improve by deviating unilaterally**: A's payoff is ≥ all other rows in same column, AND B's payoff is ≥ all other cols in same row.

### Matrix 1 — check all 4 cells

| Cell | Payoff (A, B) | A's deviation check | B's deviation check | NE? |
|------|---------------|---------------------|---------------------|-----|
| (up, left)    | (-2, -1) | A: -2 vs -1 (down) → A wants to deviate | — | ❌ |
| (up, right)   | ( 2, 0)  | A: 2 vs 1 (down) → stay ✓ | B: 0 vs -1 (left) → stay ✓ | ✅ NE |
| (down, left)  | (-1, 0)  | A: -1 vs -2 (up) → stay ✓ | B: 0 vs -1 (right) → stay ✓ | ✅ NE |
| (down, right) | ( 1, -1) | A: 1 vs 2 (up) → A wants to deviate | — | ❌ |

**Matrix 1: two NEs — (up, right) = (2, 0) and (down, left) = (-1, 0).**

### Matrix 2 — check all 4 cells

| Cell | Payoff (A, B) | A's deviation check | B's deviation check | NE? |
|------|---------------|---------------------|---------------------|-----|
| (up, left)    | ( 0, -2) | A: 0 vs -2 (down) → stay ✓ | B: -2 vs 0 (right) → B wants to deviate | ❌ |
| (up, right)   | (-1,  0) | A: -1 vs 0 (down) → A wants to deviate | — | ❌ |
| (down, left)  | (-2,  1) | A: -2 vs 0 (up) → A wants to deviate | — | ❌ |
| (down, right) | ( 0, -1) | A: 0 vs -1 (up) → stay ✓ | B: -1 vs 1 (left) → B wants to deviate | ❌ |

**Matrix 2: NO pure-strategy Nash equilibrium.**

(Such a game has only a *mixed-strategy* NE, but those are not asked here.)

**Marking hints:**
- Showing the 4-cell check with both players' deviation analysis for each matrix = 6 marks (3 per matrix).
- Correctly identifying both NEs in Matrix 1 = 1 mark.
- Correctly identifying NO NE in Matrix 2 = 1 mark.
- **Common mistake:** finding only one NE in Matrix 1 (multiple NEs are common; list ALL).
- **Common mistake:** in Matrix 2, claiming an NE exists because you only checked one player's incentive.

**Time target:** 8 min.

---

## Q4(c) [7 marks] — Pareto Optimal Outcomes

**Method.** Cell `c` is Pareto optimal iff no other cell **weakly dominates** it (i.e., no other cell makes both players' payoffs ≥ with at least one strict inequality).

### Matrix 1 — pair-compare each cell

- **(-2, -1) [up, left]:** dominated by (2, 0)? A: 2 > -2 ✓, B: 0 > -1 ✓. **Dominated → NOT PO.**
- **(2, 0) [up, right]:** any cell with A ≥ 2 and B ≥ 0? Other cells: (-2,-1) no; (-1,0) A < 2; (1,-1) A < 2. **Not dominated → PO ✓.**
- **(-1, 0) [down, left]:** dominated by (2, 0)? A: 2 > -1 ✓, B: 0 = 0 ✓ (and at least one strict). **Dominated → NOT PO.**
- **(1, -1) [down, right]:** dominated by (2, 0)? A: 2 > 1 ✓, B: 0 > -1 ✓. **Dominated → NOT PO.**

**Matrix 1 Pareto-optimal set: {(up, right) = (2, 0)} — a single outcome.**

### Matrix 2 — pair-compare each cell

- **(0, -2) [up, left]:** dominated by (0, -1)? A: 0 = 0 ✓, B: -1 > -2 ✓. **Dominated → NOT PO.**
- **(-1, 0) [up, right]:** any cell where A ≥ -1 AND B ≥ 0? (0,-2) B < 0 no; (-2,1) A < -1 no; (0,-1) B < 0 no. **Not dominated → PO ✓.**
- **(-2, 1) [down, left]:** any cell where A ≥ -2 AND B ≥ 1? Other cells: max B = 1 only here. **Not dominated → PO ✓.**
- **(0, -1) [down, right]:** any cell where A ≥ 0 AND B ≥ -1? (0,-2) B < -1 no; (-1,0) A < 0 no; (-2,1) A < 0 no. **Not dominated → PO ✓.**

**Matrix 2 Pareto-optimal set: {(up, right), (down, left), (down, right)} — three outcomes.**

**Marking hints:**
- Pair-compare every cell against every other = 4 marks (2 per matrix).
- Correctly identifying all PO outcomes (Matrix 1: 1; Matrix 2: 3) = 3 marks.
- **Common mistake:** confusing weak vs strict dominance — weak dominance with strict on at least one player IS enough to disqualify.
- **Common mistake:** missing the multiple PO outcomes in Matrix 2.

**Time target:** 7 min.

---

## Q4(d) [5 marks] — Social-Welfare-Maximizing Outcomes

**Method.** Compute `SW = A's payoff + B's payoff` for each cell. Pick cell(s) with the maximum sum.

### Matrix 1

| Cell | A | B | SW = A+B |
|------|---|---|----------|
| (up, left)    | -2 | -1 | **-3** |
| (up, right)   |  2 |  0 | **+2** |
| (down, left)  | -1 |  0 | **-1** |
| (down, right) |  1 | -1 |  **0** |

**Maximum SW = +2 at (up, right). Unique winner.**

### Matrix 2

| Cell | A | B | SW = A+B |
|------|---|---|----------|
| (up, left)    |  0 | -2 | **-2** |
| (up, right)   | -1 |  0 | **-1** |
| (down, left)  | -2 |  1 | **-1** |
| (down, right) |  0 | -1 | **-1** |

**Maximum SW = -1, achieved by (up, right), (down, left), and (down, right) — three-way tie.**

**Marking hints:**
- Sums shown for all 4 cells of each matrix = 3 marks.
- Correct max identification (Matrix 1: unique winner; Matrix 2: three-way tie) = 2 marks.
- **Common mistake:** missing the three-way tie in Matrix 2.

**Time target:** 4 min.

---

# Self-Grading Sheet

After finishing your cold mock, check each box:

| # | Sub-question | Marks | Got | Partial | Wrong |
|---|---|---|---|---|---|
| Q1(a) | Agent Control Loop 5 steps | 10 | ☐ | ☐ | ☐ |
| Q1(b) | MDP Discount Factor | 7 | ☐ | ☐ | ☐ |
| Q1(c) | Social Property + 5 Trends | 4 | ☐ | ☐ | ☐ |
| Q1(d) | "Isn't It Just Social Science?" | 4 | ☐ | ☐ | ☐ |
| Q2(a) | 3 Node Types + Network | 10 | ☐ | ☐ | ☐ |
| Q2(b) | Should Clean Up? | 6 | ☐ | ☐ | ☐ |
| Q2(c) | EU(Yes) = -10, EU(No) = 0 | 9 | ☐ | ☐ | ☐ |
| Q3(a) | LLM-Powered MAS (4 ideas) | 6 | ☐ | ☐ | ☐ |
| Q3(b) | Manipulation in Voting | 5 | ☐ | ☐ | ☐ |
| Q3(c) | Third-Price NOT Truthful | 5 | ☐ | ☐ | ☐ |
| Q3(d) | Pareto Property in Voting | 5 | ☐ | ☐ | ☐ |
| Q3(e) | Shapley for Data Pricing | 4 | ☐ | ☐ | ☐ |
| Q4(a) | Dominant Strategies | 5 | ☐ | ☐ | ☐ |
| Q4(b) | Nash Equilibria | 8 | ☐ | ☐ | ☐ |
| Q4(c) | Pareto Optimal | 7 | ☐ | ☐ | ☐ |
| Q4(d) | Social Welfare Max | 5 | ☐ | ☐ | ☐ |
| **Total** | | **100** | | | |

---

# Key Numerical Answers (cheat sheet for fast self-check)

| Item | Answer |
|------|--------|
| Q2(b) clean up if dropped | **NO** (-100 > -120) |
| Q2(b) clean up if no drop | **NO** (80 > -30) |
| Q2(b) clean up if no coffee | **NO** (0 > -20) |
| Q2(c) EU(get coffee = Yes) | **-10** |
| Q2(c) EU(get coffee = No) | **0** |
| Q2(c) Final decision | **Don't get coffee** |
| Q3(c) Counter-example values | v=10, others bid 12 and 8 → bid 13 wins, pays 8, utility = +2 |
| Q4 Matrix 1 NEs | **(up, right) and (down, left)** |
| Q4 Matrix 1 PO | **(up, right) only** |
| Q4 Matrix 1 SW max | **(up, right) = +2** |
| Q4 Matrix 2 NEs | **NO pure-strategy NE** |
| Q4 Matrix 2 PO | **(up, right), (down, left), (down, right)** |
| Q4 Matrix 2 SW max | **(up, right), (down, left), (down, right) tied at -1** |

---

# Topic Mastery Diagnostic

After grading, your weak areas should be patched with these packs (in order of impact):

| If you lost marks on… | Drill this pack tonight |
|---|---|
| Q1(a) Control Loop | Pack 01 — verbatim repeats |
| Q1(b) Discount factor | Pack 04 — MDP |
| Q1(c)(d) Conceptual | Pack 10 — Q1 grab-bag |
| Q2 Decision network | Pack 03 — coffee robot drill |
| Q3(a) LLM-MAS | Pack 05 — MAS application essay |
| Q3(b)(d) Voting | Pack 07 — voting |
| Q3(c) Auction | Pack 06 — auctions + Pack 01 §2 |
| Q3(e) Shapley | Pack 08 — coalitions |
| Q4 Game theory | Pack 02 — game theory drill (RE-DO if any wrong) |

**Tonight's priority:** if Q4 has any errors, redo all 5 matrices in Pack 02 — that's 25 guaranteed marks every year.

---

*End of AY2324 model answers.*
