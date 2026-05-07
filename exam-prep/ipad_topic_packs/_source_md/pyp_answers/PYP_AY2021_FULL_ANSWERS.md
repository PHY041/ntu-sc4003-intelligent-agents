---
title: "SC4003 — AY2021 Past Year Paper (with Model Answers)"
subtitle: "For practice — attempt before checking answers"
geometry: margin=0.7in
fontsize: 11pt
mainfont: "Helvetica"
header-includes:
  - \usepackage{fancyhdr}
  - \pagestyle{fancy}
  - \fancyhead[L]{SC4003 AY2021 — Full Answer Key}
  - \fancyhead[R]{\thepage}
---

# Instructions
- Cover the answer column when attempting.
- Time target: **2 hours total (~30 min/Q)**. Q2 is heavy (25 marks) — allow ~35 min there.
- Closed-book, calculator allowed.
- Marks total: **100 (4 Qs × 25 marks)**.

\newpage

# Question 1 (25 marks)

## Q1(a) [4 marks] — MAS objection: "Isn't it all just Social Science?"

**Question (verbatim):**

> The question 'Isn't Multi-Agent System all just Social Science?' is an objection to the multi-agent system field. Provide an argument against this objection.

**Model Answer:**

**Argument against the objection** (any one of the following, fully developed, is worth 4 marks):

**Engineering computational systems with concrete, formal protocols.** Multi-agent systems research is fundamentally an *engineering* discipline whose goal is to design *computational artefacts* — concrete protocols such as **Contract Net** (for task allocation), **Vickrey / VCG auctions** (for resource allocation), **Shapley value** (for fair payoff distribution), and **voting rules** with provable properties. These are *algorithms* that run on machines and admit formal correctness, complexity, and incentive-compatibility analysis. Social science, by contrast, *describes and explains* observed human behaviour; it does not design and prove properties of new artificial protocols.

A second supporting argument (mention if you have time):

**Algorithmic complexity is central.** MAS engages with computational complexity questions that social science does not — for example *NP-hardness of voting manipulation* (Bartholdi–Tovey–Trick), *winner-determination complexity* in combinatorial auctions, *coalition-structure generation* complexity. These are computer-science questions, not social-science ones.

**(Optional third)**: **Cross-fertilisation, not subsumption.** MAS borrows ideas from game theory and economics, but *artificial* societies of agents need not, and often should not, mirror human ones. We design protocols for AI–AI or AI–human interaction with formal guarantees that wouldn't be expected of human institutions.

**Marking hints:**
- 4 marks → one strong, well-developed argument is enough; two crisp arguments is safer.
- Examiner wants the words **"engineering"**, **"protocols"**, **"computational"** and at least one named example (CN / Vickrey / Shapley).
- Common mistake: just writing "MAS uses computers" — too thin to score 4 marks.

**Time target:** 3 min.

---

## Q1(b) [5 marks] — Optimal vs bounded-optimal agent

**Question (verbatim):**

> What is an optimal agent? What is a bounded optimal agent? Explain the difference between them.

**Model Answer:**

**Optimal agent (1.5 marks):** Given a task environment `Env` and a utility function `U`, the *optimal agent* is

`Ag_opt = argmax_{Ag ∈ AG} EU(Ag, Env)`

where `AG` is the *universal class of all possible agents* (no constraint on memory, computation, or implementation) and `EU(Ag, Env) = Σ_r P(r | Ag, Env) · U(r)` is the agent's expected utility over runs of the environment.

**Bounded-optimal agent (1.5 marks):** Given the same task and an additional **machine specification `m`** (i.e. fixed hardware: bounded memory, finite clock-rate, particular architecture), the *bounded-optimal agent* is

`Ag_opt^m = argmax_{Ag ∈ AG_m} EU(Ag, Env)`

where `AG_m ⊆ AG` is the subset of agents that can actually be **implemented on machine `m`** — agents that respect its memory, time-per-decision, and program-size constraints.

**Difference (2 marks):**

- The optimal agent is the *theoretical* best — it may require *infinite* memory, *unbounded* computation per decision, or otherwise be **unimplementable**.
- The bounded-optimal agent is the *practical* best — restricted to what can actually be built on the given hardware.
- In other words, the bounded-optimal agent is the best agent we can *engineer*; the unconstrained optimal agent may be a useful upper bound for analysis but is not itself a deliverable.

**Why bounded-optimality is the appropriate notion:** For any non-trivial environment, `Ag_opt^m` and `Ag_opt` typically differ — engineering must respect resource limits. (e.g. the universal optimal chess agent solves chess perfectly with an exponential search, whereas the bounded-optimal chess agent must use heuristics within the time control.)

**Marking hints:**
- 1 mark each for: definition of optimal, definition of bounded-optimal, the *m* / *AG_m* restriction, the practical-vs-theoretical contrast, and one short example.
- Common mistake: defining "optimal" as "always picks the best action" — that's not the formal optimality definition; it's expected-utility maximisation over runs.

**Time target:** 4 min.

---

## Q1(c) [10 marks] — 5 steps of the Agent Control Loop

**Question (verbatim):**

> Clearly list the 5 steps of the Agent Control Loop.

**Model Answer:**

The agent control loop (Wooldridge, BDI / practical-reasoning style):

**1. Observe the world (perception):** apply the *see* function to the current environment state to obtain a percept.
   `percept := see(e)`

**2. Update internal state (belief revision):** revise the agent's beliefs `B` to incorporate the new percept, using the *belief revision function* `brf`.
   `B := brf(B, percept)`

**3. Generate options (deliberation — desires):** from current beliefs and current intentions, generate candidate desires (options) using the *options* function.
   `D := options(B, I)`

**4. Filter intentions:** select a coherent subset of desires to commit to as intentions, using the *filter* function (consistency, achievability, compatibility with prior intentions).
   `I := filter(B, D, I)`

**5. Plan and execute (action selection):** form a plan to achieve the chosen intentions, then execute it.
   `π := plan(B, I); execute(π)`

The loop then repeats from step 1 with the new environment state. Together these five steps express the practical-reasoning architecture: **percept → belief revision → option generation → intention filtering → planning + execution**.

**Marking hints:**
- 2 marks per step (10 total). The exact function names (`see`, `brf`, `options`, `filter`, `plan`, `execute`) are the key terms — examiner has these on the marking key.
- Acceptable equivalent step-1 wording: "perceive environment". Acceptable step-3 wording: "deliberate / generate desires".
- Common mistake: collapsing into 3 or 4 steps (e.g. merging filter + plan, or merging options + filter). Stick to **5 steps** with the canonical function names.

**Time target:** 6 min.

---

## Q1(d) [6 marks] — Two properties of agent synthesis

**Question (verbatim):**

> Agent synthesis is a program that takes a task environment, and from this task environment automatically generates an agent that succeeds in this environment. What are the TWO properties that an agent synthesis algorithm should have? Clearly explain each of the two properties.

**Model Answer:**

The two desirable properties of an agent-synthesis algorithm `syn` are **soundness** and **completeness**.

**1. Soundness (3 marks).** `syn` is *sound* iff every agent it returns is in fact correct on the task — i.e. successfully realises the task in the given environment. Formally: whenever `syn(Env, τ)` returns an agent `Ag` (rather than reporting failure), `Ag` *succeeds in `Env` with respect to task `τ`*.

   *Why it matters:* a sound algorithm will never give us a "broken" agent. A non-sound `syn` could output agents that look reasonable but quietly fail at runtime — completely unacceptable for safety-critical settings.

**2. Completeness (3 marks).** `syn` is *complete* iff whenever a correct agent for the task exists, `syn` returns one (rather than reporting failure). Formally: if there exists any `Ag ∈ AG` that succeeds in `Env` w.r.t. `τ`, then `syn(Env, τ)` returns such an agent.

   *Why it matters:* a complete algorithm doesn't miss feasible solutions. A sound-but-incomplete `syn` is *safe* (it never lies about success) but may give up even when a correct agent exists.

**The gold standard is sound-and-complete** (always returns a correct agent whenever one exists, and never returns an incorrect one). However, soundness + completeness is often computationally infeasible, so in practice we sometimes weaken completeness — using heuristic search or approximation — while preserving soundness.

**Marking hints:**
- 1 mark for naming each property; 2 marks for explaining each correctly.
- Common mistake: confusing the directions — sound = "no false positives" (output agents are correct); complete = "no false negatives" (won't miss feasible agents).

**Time target:** 5 min.

\newpage

# Question 2 (25 marks) — Flat A vs Flat B Decision Network

**Setup (verbatim, paraphrased for clarity):**

> Assume that you want to purchase a flat and have two options: Flat A or Flat B. You want to resell the flat in a few years, so you are interested in whether the flat's value will increase. Depending on the place you choose, there is some probability of increase. You also commute by bus, so you are interested in the distance from the bus stop to the flat.
>
> If you purchase Flat A, you have probability **0.5** of finding a bus stop nearby. If you purchase Flat B, you also have probability **0.5** of finding a bus stop nearby. The probability that Flat A's value will increase is **0.6**; the probability that Flat B's value will increase is **0.4**.
>
> The utilities are given in Table Q2.

**Table Q2:**

| Which flat | Bus stop nearby? | Value will increase? | Utility |
|:---:|:---:|:---:|:---:|
| A | T | T | 0.80 |
| A | T | F | 0.40 |
| A | F | T | 0.60 |
| A | F | F | 0.10 |
| B | T | T | 0.80 |
| B | T | F | 0.30 |
| B | F | T | 0.50 |
| B | F | F | 0.05 |

**Assume bus-stop and value-increase are conditionally independent given the flat choice** (this is the standard reading of the table — there is no joint probability given).

---

## Q2(a) [10 marks] — 3 node types + draw decision network

**Question (verbatim):**

> What are the three types of nodes in a decision network for this problem? Draw the decision network.

**Model Answer:**

**Three node types (3 marks):**

1. **Chance node** (drawn as an *oval/ellipse*) — a random variable with a conditional probability table. Here we have **two** chance nodes:
   - `BusStopNearby?` with `P(T | A) = 0.5`, `P(T | B) = 0.5`.
   - `ValueIncrease?` with `P(T | A) = 0.6`, `P(T | B) = 0.4`.
2. **Decision node** (drawn as a *rectangle*) — a variable the agent chooses. Here: `WhichFlat?` with values `{A, B}`.
3. **Utility node** (drawn as a *diamond*) — utility as a deterministic function of its parents, given by Table Q2.

**Network (7 marks):**

```
            +---------------------+
            |    WhichFlat?       |   (Decision — rectangle)
            |       A / B         |
            +----------+----------+
                       |
              +--------+--------+
              |                 |
              v                 v
     ( BusStopNearby? )    ( ValueIncrease? )   (Chance — ovals)
     (P=0.5 for A&B)       (P=0.6|A, 0.4|B)
              \                 /
               \               /
                v             v
                <  Utility  >        (Utility — diamond)
                     ^
                     |
            (also arrow WhichFlat --> Utility, since utility depends on flat too)
```

**Edge list (write all five arrows on your exam script):**

| From | To | Type |
|------|-----|------|
| `WhichFlat` | `BusStopNearby` | solid (causal — flat choice determines bus probability) |
| `WhichFlat` | `ValueIncrease` | solid (causal — flat choice determines value-increase probability) |
| `WhichFlat` | `Utility` | solid (utility depends on the flat) |
| `BusStopNearby` | `Utility` | solid |
| `ValueIncrease` | `Utility` | solid |

**Notes on the structure:**

- There is **no information arc** here, because both chance variables (`BusStopNearby`, `ValueIncrease`) are realised *after* the decision is made — they are not observed first. So the decision is a *one-shot* choice, not a sequential one (unlike the coffee-robot decision network where Drop is observed before CleanUp).
- `BusStopNearby` and `ValueIncrease` are **conditionally independent given `WhichFlat`** — there is no edge between them.

**Marking hints:**
- 3 marks for the three node types with shape + role.
- 7 marks for the diagram. Must show all 5 arrows; must have the utility diamond; the 2 chance ovals; the 1 decision rectangle.
- Common mistake: drawing only one chance node (combining bus and value into "outcomes"). The problem has two distinct chance variables.

**Time target:** 10 min.

---

## Q2(b) [15 marks] — Expected utility of buying each flat; which to buy?

**Question (verbatim):**

> What is the expected utility of buying each flat? Which flat should you buy? Show clearly the detailed steps of deriving your answers.

**Model Answer:**

**Approach.** For each value of the decision `WhichFlat ∈ {A, B}`, compute

`EU(WhichFlat) = Σ_{(bus,value)} P(bus | flat) · P(value | flat) · U(flat, bus, value)`

(using conditional independence of bus and value given flat).

---

### Step 1 — `EU(WhichFlat = A)`

Joint probabilities given A (`P(bus=T|A) = 0.5`, `P(val=T|A) = 0.6`):

| Bus | Value | P(bus, val ∣ A) | U(A, bus, val) | Contribution |
|:---:|:-----:|:---------------:|:--------------:|:-----------:|
| T   | T     | 0.5 × 0.6 = **0.30** | 0.80 | 0.30 × 0.80 = **0.240** |
| T   | F     | 0.5 × 0.4 = **0.20** | 0.40 | 0.20 × 0.40 = **0.080** |
| F   | T     | 0.5 × 0.6 = **0.30** | 0.60 | 0.30 × 0.60 = **0.180** |
| F   | F     | 0.5 × 0.4 = **0.20** | 0.10 | 0.20 × 0.10 = **0.020** |

Probability check: `0.30 + 0.20 + 0.30 + 0.20 = 1.00` ✓

`EU(A) = 0.240 + 0.080 + 0.180 + 0.020 = 0.520`

---

### Step 2 — `EU(WhichFlat = B)`

Joint probabilities given B (`P(bus=T|B) = 0.5`, `P(val=T|B) = 0.4`):

| Bus | Value | P(bus, val ∣ B) | U(B, bus, val) | Contribution |
|:---:|:-----:|:---------------:|:--------------:|:-----------:|
| T   | T     | 0.5 × 0.4 = **0.20** | 0.80 | 0.20 × 0.80 = **0.160** |
| T   | F     | 0.5 × 0.6 = **0.30** | 0.30 | 0.30 × 0.30 = **0.090** |
| F   | T     | 0.5 × 0.4 = **0.20** | 0.50 | 0.20 × 0.50 = **0.100** |
| F   | F     | 0.5 × 0.6 = **0.30** | 0.05 | 0.30 × 0.05 = **0.015** |

Probability check: `0.20 + 0.30 + 0.20 + 0.30 = 1.00` ✓

`EU(B) = 0.160 + 0.090 + 0.100 + 0.015 = 0.365`

---

### Step 3 — Compare and decide

```
EU(A) = 0.520
EU(B) = 0.365
EU(A) − EU(B) = 0.155 > 0
```

**∴ Buy Flat A.** Its expected utility (0.520) is higher than Flat B's (0.365) by 0.155 utils.

**Intuition:** Flat A wins on *both* uncertain dimensions — same bus-stop probability (0.5 = 0.5) but higher probability of value increase (0.6 > 0.4) — and its utility table is also pointwise weakly better (0.40 > 0.30, 0.60 > 0.50, 0.10 > 0.05) except for the (T, T) cell where A and B tie at 0.80. So A *stochastically dominates* B in this problem.

**Marking hints:**
- 6 marks for `EU(A)` calculation (all four joint probabilities × utilities, plus sum).
- 6 marks for `EU(B)` calculation.
- 3 marks for the comparison + final decision.
- Show the multiplication table explicitly. Examiners give partial credit if working is visible even with arithmetic slips.
- Common mistake: forgetting the **independence assumption** (multiplying the bus-prob and value-prob). Some students tried to read the table as a *joint* CPT — but with only marginal probabilities given, the standard reading is conditional independence.

**Time target:** 15 min.

\newpage

# Question 3 (25 marks)

## Q3(a) [5 marks] — MAS application: COVID-19 hospital robots

**Question (verbatim):**

> Novel coronavirus (COVID-19) is very contagious. Robots might be useful to help combat the spread of the deadly coronavirus, e.g., using robots to deliver medicine, food, disinfect rooms, or even perform surgeries. List and briefly explain a few key ideas in multi-agent systems which can be used to build such a system in which many robots interact with humans including patients, doctors, and nurses.

**Model Answer:**

A hospital fleet of medical robots is naturally a *multi-agent system*. Three or four key MAS ideas from the course apply:

**1. Cooperation and coordination.** Multiple robots share corridors, lifts, and patient rooms; they need *collision avoidance*, shared task queues, and lock/release protocols on contested resources (an ICU lift, a single decontamination bay). Use *joint intentions* so a delivery robot and a disinfection robot can sequence access to a room without conflict.

**2. Negotiation via Contract Net.** When a new task arrives ("transfer Patient 12 from Room 305 to OR-2"), a central scheduler (manager) **announces** the task; idle robots evaluate based on their current location and battery and **bid**; the manager **awards** to the lowest-cost bidder. *Sub-contracting* lets one robot decompose ("get patient" + "get equipment") and recruit a partner. **Leveled commitment** lets a robot break a low-priority cleaning contract when a higher-priority emergency contract arrives.

**3. Communication via a shared ontology.** Robots, patients, doctors and nurses must agree on the meaning of messages — *patient ID*, *room state* (clean / contaminated), *priority level*. Without a shared ontology, mixing fleets from multiple vendors fails.

**4. Reactive (real-time) layer for safety-critical response.** A purely deliberative agent that re-plans every second is unsafe in a dynamic, human-occupied environment. A *reactive layer* (subsumption-style obstacle avoidance, emergency-stop on human proximity) is bolted underneath the deliberative scheduler so that fast safety responses pre-empt long-term planning.

(*Optional 5th if time:* **Imperfect-information reasoning / belief modelling** — robots can't directly observe whether a room is contaminated; they update beliefs from sensor readings + last-cleaning timestamps.)

**Marking hints:**
- 5 marks → 3 well-named bullets are sufficient; 4 is generous insurance.
- Examiner rewards explicit *naming* of MAS concepts: Contract Net, joint intentions, reactive vs deliberative, shared ontology.
- Common mistake: writing a generic essay about robotics without naming the MAS concepts.

**Time target:** 5 min.

---

## Q3(b) [5 marks] — Apply Contract Net to mask production

**Question (verbatim):**

> During the COVID-19 crisis, masks are in short supply in many countries including Singapore. Assume that Singapore is starting its own mask production lines to meet the increasing demand. Building a mask production line involves many activities such as getting the equipment, getting raw materials, and hiring workers. Briefly describe how you can use CONTRACT NET to allocate tasks to build a mask production line.

**Model Answer:**

The Contract Net (CN) protocol allocates tasks via a *manager–contractor* negotiation in five stages. Map each stage to the mask-production setting:

**1. Recognition.** The *manager* (project director / national mask-production coordinator) recognises that building a mask line cannot be done alone — distinct sub-tasks include `procure equipment`, `procure raw materials`, `hire workers`, `set up factory premises`, `obtain licences`. The manager is unable or unwilling to perform all sub-tasks personally.

**2. Announcement.** The manager **broadcasts a task announcement** for each sub-task (e.g. "supply 10 N95 production machines by 30-Jun, ISO 13485 certified"). The announcement specifies *eligibility* (certified suppliers only), *task description*, *bid format* (price + lead time), and *expiration* (deadline for bids).

**3. Bidding.** Equipment vendors, raw-material suppliers, recruitment agencies, etc. evaluate each announcement against their own capabilities and submit *bids* (price + delivery date + quality guarantees). Agents that cannot meet the spec stay silent.

**4. Awarding.** The manager evaluates received bids on a multi-criterion score (cost, lead time, reliability) and **awards** the contract to the best bid for each sub-task. Loser bids are discarded.

**5. Expediting.** Each *awarded contractor* executes the sub-task (delivers machines, ships materials, recruits workers) and reports completion to the manager. If a contractor itself cannot perform alone (e.g. the equipment vendor needs sub-components), they apply CN recursively as a manager — this is *sub-contracting* and yields a hierarchical task tree.

**Why CN fits:** the mask-production problem is a **decentralised resource-allocation** problem with multiple potential providers and heterogeneous capabilities — exactly the setting CN was designed for.

**Marking hints:**
- Each of the 5 stages mapped to mask production = 1 mark each.
- Bonus credit for mentioning *sub-contracting* explicitly (showing recursion to deeper sub-tasks).
- Common mistake: just listing the 5 stages generically without the mask-production mapping.

**Time target:** 5 min.

---

## Q3(c) [5 marks] — Truthfulness of third-price auction ★★★

**Question (verbatim):**

> Vickrey auctions are one-shot second-price sealed-bid auctions. We have seen the advantages of second-price auctions over first-price auctions in class: truth telling is a dominant strategy in a Vickrey auction. Now we introduce a third-price auction in which the winner is the highest bidder, and he pays the third highest bid. Is truth telling still a dominant strategy? Briefly explain your answer.

**Model Answer:**

**No — truth-telling is NOT a dominant strategy in a third-price auction.**

**Counter-example.** Suppose your true value is `v = 10`, and the other agents bid `12` and `8`. Then:

| Strategy | Outcome | Utility |
|----------|---------|---------|
| Truthful: `b = 10` | You lose (12 wins, since 12 > 10 > 8) | 0 |
| Strategic: `b = 13` | You win (13 > 12 > 8); pay 3rd-highest = **8** | `10 − 8 = 2 > 0` |

By **overbidding** (bidding above your true value), you can strictly increase your payoff from 0 to 2. Hence truth-telling is *strictly dominated* in this scenario by a non-truthful bid — so truth-telling is **not** a dominant strategy.

**Intuition.** In Vickrey (2nd-price), the price you pay equals the **bid that just-loses to you**, so any incentive to overbid is zero (overbidding only matters if it lets you win a bad auction at a price > v, which is bad). In **third-price**, the price you pay (the 3rd-highest bid) is **decoupled** from the bid that just beats yours (the 2nd-highest). You can bid arbitrarily high — even above your true value — without changing the price you'd pay if you win. So overbidding is a free option: it can only let you win additional auctions, and the price is set independently. Truth-telling is *not* the best response.

**∴ Third-price auctions are not incentive-compatible.**

**Marking hints:**
- A *concrete numerical counter-example* with v = 10 and others (12, 8) gets full marks fastest.
- The intuition about "decoupling of bid and price" is the conceptual reason and earns the last mark.
- Common mistake: arguing it is truthful by analogy with Vickrey — students sometimes assume "second-price truthful, so any kth-price truthful". Wrong.

**Time target:** 4 min.

---

## Q3(d) [5 marks] — Core of a coalitional game

**Question (verbatim):**

> Consider a coalitional game with agents Ag = {1, 2} and a characteristic function v defined by v({1}) = 7, v({2}) = 13, v({1, 2}) = 25. With reference to this example, explain the meaning of the core of a coalitional game.

**Model Answer:**

**Definition of the core.** A payoff vector `x = (x₁, x₂, …, xₙ)` is in the **core** of a coalitional game `⟨N, v⟩` iff:

(a) **Efficiency:** `Σᵢ xᵢ = v(N)` — the grand coalition's value is fully distributed.

(b) **Coalitional rationality:** for every coalition `S ⊆ N`, `Σ_{i ∈ S} xᵢ ≥ v(S)` — no sub-coalition can profitably defect, because each sub-coalition's members already get *at least* what they could earn on their own.

The core is therefore the set of **stable** payoff distributions: in any payoff in the core, no group of agents has incentive to walk away and form their own coalition.

**Apply to the example.** With `N = {1, 2}`, `v({1}) = 7`, `v({2}) = 13`, `v({1, 2}) = 25`:

- **Efficiency:** `x₁ + x₂ = 25`.
- **Coalitional rationality:**
   - `S = {1}`: `x₁ ≥ 7`.
   - `S = {2}`: `x₂ ≥ 13`.
   - `S = {1, 2}`: `x₁ + x₂ ≥ 25` (already an equality from efficiency, so non-binding).

Solving: `x₁ ≥ 7` and `x₂ = 25 − x₁ ≥ 13`, giving `x₁ ≤ 12`.

**∴ Core = `{ (x₁, x₂) : 7 ≤ x₁ ≤ 12, x₂ = 25 − x₁ }`** — a non-empty line-segment.

**Interpretation.** Any allocation in this segment is *stable*. Player 1 must get *at least* 7 (otherwise they would walk away and earn 7 alone) and *at most* 12 (otherwise player 2's share drops below 13 and player 2 walks away). Allocations outside this range — e.g. (5, 20) or (15, 10) — are **not in the core** because some player has incentive to break the grand coalition.

**Marking hints:**
- 2 marks for the core definition (efficiency + coalitional rationality).
- 2 marks for setting up `x₁ ≥ 7`, `x₂ ≥ 13`, `x₁ + x₂ = 25` and solving.
- 1 mark for the interpretation (stability / no-defection).
- Common mistake: treating the core as a *single* payoff vector — it's a **set** (in 2-player games, a line segment).

**(Optional bonus — Shapley for the same game, included for cross-checking.)**

`φ₁ = ½ · v({1}) + ½ · [v({1,2}) − v({2})] = ½(7) + ½(25−13) = 3.5 + 6 = 9.5`
`φ₂ = ½ · v({2}) + ½ · [v({1,2}) − v({1})] = ½(13) + ½(25−7) = 6.5 + 9 = 15.5`

Sanity: `φ₁ + φ₂ = 25` ✓. Is the Shapley value in the core? Check `7 ≤ 9.5 ≤ 12` ✓. **Yes** — here Shapley is in the core, but in general it need not be.

**Time target:** 5 min.

---

## Q3(e) [5 marks] — Does Borda count satisfy the Pareto property?

**Question (verbatim):**

> Does the Borda count satisfy the Pareto property? Explain your answer.

**Model Answer:**

**Yes — Borda count satisfies the Pareto property.**

**Definition recap.**
- *Pareto property (in voting):* if **every** voter strictly prefers candidate A to candidate B, then in the social ranking A must rank above B.
- *Borda count:* with `m` candidates, each voter assigns rank-`i`-from-the-top a score of `m − i` (so 1st = `m−1`, 2nd = `m−2`, …, last = 0). Sum scores across voters; higher Borda score wins.

**Proof.** Suppose every voter prefers A to B. Then in *every* voter's individual ranking, A is placed strictly above B — so A receives strictly more Borda points than B from *every* voter. Summing across voters,

`Borda(A) = Σ_v (Borda points A gets from voter v) > Σ_v (Borda points B gets from voter v) = Borda(B)`

(strict inequality, since each summand is strictly larger). Therefore A's total Borda score strictly exceeds B's, so A ranks above B in the social ordering. **The Pareto property holds.**

**Worked example to illustrate.** Three candidates `{A, B, C}`, two voters both rank `A > B > C`. Borda points: A = 2 + 2 = 4; B = 1 + 1 = 2; C = 0. So A > B socially. ✓ (As required, since both voters prefer A to B.)

**Wider context (mention for top marks).** The Pareto property is one of Arrow's four desiderata (with universal domain, IIA, and non-dictatorship). Borda satisfies Pareto **and** non-dictatorship **and** universal domain, but **violates IIA** — adding/removing a third candidate can flip the social A-vs-B ordering. (This is consistent with Arrow's impossibility theorem: no rule satisfies all four for ≥ 3 alternatives.)

**Marking hints:**
- 1 mark for "yes" + 1 mark for stating the Pareto property correctly.
- 2 marks for the rank-by-rank argument that A's Borda score strictly exceeds B's.
- 1 mark for the worked example or Arrow context.
- Common mistake: confusing Pareto with IIA. The Pareto property is unanimity-respecting; IIA is about insensitivity to irrelevant alternatives.

**Time target:** 5 min.

\newpage

# Question 4 (25 marks) — Game Theory Matrix

**Setup (verbatim):**

> Consider the payoff matrix in Table Q4. The first number in each entry is the payoff received by the row player A, while the second number is the payoff received by the column player B.

**Table Q4:**

| | B: left | B: middle | B: right |
|---|:---:|:---:|:---:|
| **A: up**     | (4, 2) | (4, 3) | (5, 2) |
| **A: middle** | (2, 4) | (2, 4) | (3, 5) |
| **A: down**   | (4, 1) | (5, 0) | (4, 1) |

---

## Q4(a) [5 marks] — Dominant strategies

**Question (verbatim):**

> Identify the dominant strategies (if any) of each player in the payoff matrix. Briefly explain your answer.

**Model Answer:**

### Player A (rows)

A's payoffs by row, holding B's column fixed:

| | B: left | B: middle | B: right |
|---|:---:|:---:|:---:|
| **up**     | 4 | 4 | 5 |
| **middle** | 2 | 2 | 3 |
| **down**   | 4 | 5 | 4 |

**Compare row `up` against row `middle`:** at every column, up's payoff is strictly greater than middle's (4 > 2, 4 > 2, 5 > 3). **So `up` strictly dominates `middle`.** A would never play `middle`.

**Compare row `up` against row `down`:** at left, 4 = 4 (tie); at middle, 4 < 5 (down better); at right, 5 > 4 (up better). Inconsistent across columns.

**Conclusion for A:** **No single overall dominant strategy** for A — but `up` strictly dominates `middle`, so we can eliminate `middle` by iterated dominance. After elimination, A still chooses between `up` and `down`.

### Player B (columns)

B's payoffs by column, holding A's row fixed:

| | A: up | A: middle | A: down |
|---|:---:|:---:|:---:|
| **left**   | 2 | 4 | 1 |
| **middle** | 3 | 4 | 0 |
| **right**  | 2 | 5 | 1 |

**Compare column `left` against column `right`:** at A=up, 2 = 2 (tie); at A=middle, 4 < 5 (right better); at A=down, 1 = 1 (tie). So `right` weakly dominates `left` (one strict inequality, two ties). **B would never strictly prefer `left` over `right`.**

**Compare column `middle` against `right`:** at A=up, 3 > 2 (middle better); at A=middle, 4 < 5 (right better); inconsistent.

**Conclusion for B:** **No overall dominant strategy** for B — but `right` weakly dominates `left`, so `left` can be eliminated by iterated weak dominance.

**Summary:** *Neither player has a single overall dominant strategy. By iterated dominance:* A's `middle` is strictly dominated by `up`; B's `left` is weakly dominated by `right`.

**Marking hints:**
- Show the row-by-row / column-by-column comparison explicitly.
- State whether dominance is *strict* or *weak* — A's up-over-middle is **strict**; B's right-over-left is **weak**.
- Common mistake: missing the up-strictly-dominates-middle observation because students compare only row-up vs row-down.

**Time target:** 6 min.

---

## Q4(b) [8 marks] — Nash equilibria

**Question (verbatim):**

> Identify which strategy pairs (if any) in the payoff matrix are in Nash equilibrium. Briefly explain your answer.

**Model Answer:**

A pure-strategy Nash equilibrium is a cell where neither player wants to unilaterally deviate. Check each of the 9 cells.

**For each cell I check:**
- *A's check:* is A's payoff at this cell ≥ A's payoff in all other rows of the same column?
- *B's check:* is B's payoff at this cell ≥ B's payoff in all other columns of the same row?

| Cell | (A, B) | A's column | A's max in col | B's row | B's max in row | NE? |
|------|--------|-----------:|----------------|---------|----------------|----|
| (up, left)     | (4, 2) | left: 4, 2, 4 | 4 (up tied) ✓ | row up: 2, 3, 2 | 3 (mid) — B deviates | ✗ |
| (up, middle)   | (4, 3) | mid:  4, 2, 5 | 5 (down) — A deviates | — | — | ✗ |
| (up, right)    | (5, 2) | right: 5, 3, 4 | 5 (up) ✓     | row up: 2, 3, 2 | 3 (mid) — B deviates | ✗ |
| (mid, left)    | (2, 4) | left: 4, 2, 4 | 4 (up/down) — A deviates | — | — | ✗ |
| (mid, middle)  | (2, 4) | mid:  4, 2, 5 | 5 (down) — A deviates | — | — | ✗ |
| (mid, right)   | (3, 5) | right: 5, 3, 4 | 5 (up) — A deviates | — | — | ✗ |
| (down, left)   | (4, 1) | left: 4, 2, 4 | 4 (up/down) ✓ | row down: 1, 0, 1 | 1 (left/right) ✓ | **✓ NE** |
| (down, middle) | (5, 0) | mid:  4, 2, 5 | 5 (down) ✓   | row down: 1, 0, 1 | 1 — B deviates | ✗ |
| (down, right)  | (4, 1) | right: 5, 3, 4 | 5 (up) — A deviates | — | — | ✗ |

**Only one pure-strategy Nash equilibrium: `(down, left) = (4, 1)`.**

**Verification.** At `(down, left)`:
- *A's deviation*: from `(down, L)` A could move to `(up, L)` for payoff 4 (tie, no incentive), or `(mid, L)` for payoff 2 (worse). So A is content. ✓
- *B's deviation*: from `(down, L)` B could move to `(down, M)` for payoff 0 (worse), or `(down, R)` for payoff 1 (tie, no incentive). So B is content. ✓

This is a **weak** NE because both players are tied with at least one alternative — but neither *strictly* prefers to deviate, which is sufficient.

**Cross-check with iterated dominance from Q4(a):** A's `middle` is strictly dominated; B's `left` is weakly dominated by `right`. After eliminating A's middle, in the remaining 2×3 game between A:{up, down} and B:{left, middle, right}, we'd find:
- A's payoff for up: 4, 4, 5; for down: 4, 5, 4. Neither row strictly dominates the other.
- B's payoff in row up: 2, 3, 2 → max at middle. In row down: 1, 0, 1 → max at left/right (tie).

The cell-by-cell NE check above already incorporates these observations, confirming `(down, left)` is the unique pure NE.

**Marking hints:**
- 8 marks for checking all 9 cells. Show at least the deviation analysis for the actual NE plus 4–5 representative non-NE cells.
- Examiner expects a **table** or systematic check, not just a single asserted answer.
- Common mistake: stopping at `(up, middle)=(4,3)` and calling it a NE because it "looks reasonable" — but A would deviate to `(down, middle) = 5 > 4`.

**Time target:** 8 min.

---

## Q4(c) [7 marks] — Pareto optimal outcomes

**Question (verbatim):**

> Identify which outcomes in the payoff matrix are Pareto optimal. Briefly explain your answer.

**Model Answer:**

**Definition recap.** A cell is Pareto optimal (PO) iff no other cell weakly dominates it (i.e. no other cell has both players ≥ and at least one strictly >).

Check each of the 9 cells.

| Cell | (A, B) | Dominated by? | PO? |
|------|--------|---------------|-----|
| (up, left)    | (4, 2) | (up, middle) = (4, 3): A=4 (tie), B=3 > 2. **Dominated.** | ✗ |
| (up, middle)  | (4, 3) | None. (Let's verify: vs (5,2): B 2<3. vs (3,5): A 3<4. vs (4,2): doesn't dominate up (B 2<3). vs (mid,R)=(3,5): A 3<4. Not dominated.) | **PO ✓** |
| (up, right)   | (5, 2) | None. (vs (4,3): A 4<5; vs (3,5): A 3<5; vs (down,M)=(5,0): same A=5, but B=0 < 2 → (5,2) dominates (5,0), not vice versa.) | **PO ✓** |
| (mid, left)   | (2, 4) | (mid, right) = (3, 5): A=3 > 2, B=5 > 4. **Dominated.** | ✗ |
| (mid, middle) | (2, 4) | (mid, right) = (3, 5): same dominance. **Dominated.** | ✗ |
| (mid, right)  | (3, 5) | None. (vs (5,2): B 2<5; vs (4,3): B 3<5; vs (4,2): B 2<5. Not dominated.) | **PO ✓** |
| (down, left)  | (4, 1) | (up, left) = (4, 2): A=4 (tie), B=2 > 1. **Dominated.** | ✗ |
| (down, middle)| (5, 0) | (up, right) = (5, 2): A=5 (tie), B=2 > 0. **Dominated.** | ✗ |
| (down, right) | (4, 1) | (up, left) = (4, 2): A=4 (tie), B=2 > 1. **Dominated.** | ✗ |

**Pareto optimal outcomes (3): `(up, middle) = (4, 3)`, `(up, right) = (5, 2)`, and `(middle, right) = (3, 5)`.**

**Interpretation.** These three outcomes form the Pareto frontier — moving between them trades A's payoff against B's. (4, 3) is balanced; (5, 2) maximises A; (3, 5) maximises B.

**Cross-check with Q4(b).** Note the unique NE `(down, left) = (4, 1)` is **NOT** Pareto optimal — it is dominated by `(up, left) = (4, 2)` (B is strictly better, A is tied). This is a **classic Prisoner's-Dilemma-flavoured outcome**: rational unilateral best-response leads players to a cell that *every* Pareto-optimal cell improves upon.

**Marking hints:**
- For each cell you call NOT-PO, explicitly name the dominating cell.
- Identifying all 3 PO outcomes = 6 marks; the NE-vs-PO cross-check = 1 mark.
- Common mistake: missing one of the 3 PO outcomes, especially `(middle, right) = (3, 5)` because its A payoff is low.

**Time target:** 8 min.

---

## Q4(d) [5 marks] — Social welfare maximisers

**Question (verbatim):**

> Identify which outcomes in the payoff matrix maximize social welfare. Briefly explain your answer.

**Model Answer:**

**Definition.** Social welfare of an outcome = sum of all players' payoffs. Compute for each cell.

| Cell | (A, B) | Sum |
|------|--------|----:|
| (up, left)     | (4, 2) | 4 + 2 = **6** |
| (up, middle)   | (4, 3) | 4 + 3 = **7** |
| (up, right)    | (5, 2) | 5 + 2 = **7** |
| (mid, left)    | (2, 4) | 2 + 4 = **6** |
| (mid, middle)  | (2, 4) | 2 + 4 = **6** |
| (mid, right)   | (3, 5) | 3 + 5 = **8** ★ |
| (down, left)   | (4, 1) | 4 + 1 = **5** |
| (down, middle) | (5, 0) | 5 + 0 = **5** |
| (down, right)  | (4, 1) | 4 + 1 = **5** |

**Maximum sum = 8, achieved uniquely at `(middle, right) = (3, 5)`.**

**∴ The social-welfare-maximising outcome is `(middle, right)` with utilities (3, 5) and total welfare 8.**

**Cross-check / commentary:**
- The SW maximiser `(middle, right)` *is* Pareto optimal ✓ (as expected — SW maximisers are always PO).
- The SW maximiser is **NOT** the unique NE `(down, left) = (4, 1)` (welfare = 5). Equilibrium play loses 3 utils of welfare relative to the cooperative cell — another Prisoner's-Dilemma-style signature.
- Among the three Pareto-optimal cells, `(middle, right)` is most pro-B (B gets 5), and the welfare maximiser; `(up, right)` is most pro-A (A gets 5, welfare = 7); `(up, middle)` is balanced (welfare = 7).

**Marking hints:**
- Show the sums for **all 9 cells** (not just the winner).
- 1 sentence cross-check linking to Q4(b)/(c) earns the closing mark.
- Common mistake: *averaging* instead of summing; or stopping at the first 7-tie and missing the unique 8 at `(mid, R)`.

**Time target:** 5 min.

---

# END OF PAPER

**Total marks: 4 + 5 + 10 + 6 (Q1) + 10 + 15 (Q2) + 5 + 5 + 5 + 5 + 5 (Q3) + 5 + 8 + 7 + 5 (Q4) = 100 marks. ✓**

**Strategic notes for AY2021:**

- **Q2 is the hardest question** in this paper — 25 marks all on Flat A vs B with two chance variables. Allow ~35 minutes.
- **Q1(c) is a 10-mark gift** if you've memorised the Agent Control Loop's 5 steps — it repeats verbatim in AY2324.
- **Q3 is well-covered by the topic packs**: CN application (Pack 09), third-price auction (Pack 06), core (Pack 08), Borda+Pareto (Pack 07).
- **Q4 is a 3×3 matrix** (the only 3×3 in the 5-year corpus along with AY2223). Allow extra time per sub-part because there are 9 cells to scan.
- **Highest-yield pre-exam drill:** the EU computation pattern (Q2b — 4 outcomes × 2 decisions = 8 multiplications); the third-price counter-example (Q3c — almost certainly recurs).
