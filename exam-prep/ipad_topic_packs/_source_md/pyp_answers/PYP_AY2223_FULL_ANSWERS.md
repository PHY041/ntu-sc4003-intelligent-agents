---
title: "SC4003 — AY2223 Past Year Paper (with Model Answers)"
subtitle: "For practice — attempt before checking answers"
geometry: margin=0.7in
fontsize: 11pt
mainfont: "Helvetica"
header-includes:
  - \usepackage{fancyhdr}
  - \pagestyle{fancy}
  - \fancyhead[L]{SC4003 PYP — AY2223 Model Answers}
  - \fancyhead[R]{\thepage}
---

# Instructions
- Cover the **Model Answer** column when attempting; only check after you finish.
- Time target: **2 hours total** (~30 min/Q).
- Closed-book, calculator allowed.
- This paper has the **Bayes' theorem flu-doctor question** (Q2(c), 12 marks) — do this carefully; it's the trickiest item on the paper.

**Marks summary:** Q1 = 25, Q2 = 25, Q3 = 25, Q4 = 25 → **100 total.**

---

# Question 1 (25 marks)

## Q1(a) [5 marks] — Five computing trends

**Question (verbatim):**
> "List the FIVE ongoing trends that have led to the emergence of the multiagent systems field."

**Model Answer:**

The five ongoing trends in the history of computing are:

1. **Ubiquity** — the continuous price-performance improvement of computing means processors have become pervasive. Computing power is now embedded in nearly every artefact.

2. **Interconnection** — computers have shifted from isolated machines to **networked / distributed** systems; standard protocols and the Internet allow them to find and communicate with one another.

3. **Intelligence** — the complexity of tasks we can automate has steadily grown (from arithmetic, to control systems, to perception, to reasoning, to natural language). The intelligence threshold of automatable tasks keeps rising.

4. **Delegation** — humans give computers more and more **control**, including in safety-critical domains (autopilots, surgical robots, fly-by-wire). We delegate authority to act on our behalf.

5. **Human-orientation** — programming abstractions have moved closer to human concepts: from binary, to procedural, to OO, to **agent-oriented** (goals, intentions, beliefs). Programmers reason in increasingly human-like terms.

**Mnemonic:** "**U-I-I-D-H**" — Ubiquity, Interconnection, Intelligence, Delegation, Human-orientation.

**Marking hints:**
- 1 mark per correctly named trend.
- Examiner accepts paraphrases ("connectivity" for interconnection, "abstraction" for human-orientation), but a 1-line explanation per trend earns full credit.
- Common mistake: listing only 4 (people forget "delegation").

**Time target:** 4 min.

---

## Q1(b) [6 marks] — When are individual agents required?

**Question (verbatim):**
> "What are the two situations where individual agents are required? Provide an example of such agents for each situation."

**Model Answer:**

The two situations are:

### 1. The environment is **inaccessible / partially observable / dynamic / complex**

When the environment cannot be controlled centrally and full information is not available, an agent embedded *in* the environment must perceive locally and react in real time.

**Example:** an **autonomous Mars rover** — Earth-based teleoperation is impossible because of the round-trip light delay (4–24 minutes one-way). The rover must sense, decide and act locally to avoid hazards. Other valid examples: stock-trading agents in volatile markets; thermostats in dynamic temperature environments.

### 2. The agent acts on behalf of a user with their own preferences and goals (**user-delegation / personalised assistance**)

When the application's purpose is to do something *for* a specific user — taking initiative, making decisions, mediating with other agents — we need an agent that represents the user's interests.

**Example:** a **personal travel-planner agent** that books flights and hotels matching a user's preferences (frequent-flyer programme, dietary needs, budget). Other valid examples: a personal email-filtering agent; an intelligent tutoring agent customised to a student's learning style; an LLM-based personal assistant (e.g., ChatGPT in agent mode).

**Marking hints:**
- 2 marks for each named situation + 1 mark for each example = 6 marks.
- Common mistake: giving the same kind of example for both situations (be sure they are different — one environmental, one user-delegated).

**Time target:** 5 min.

---

## Q1(c) [6 marks] — Reactive agent: see and action

**Question (verbatim):**
> "A purely reactive agent can be defined using two functions: $\text{see}: E \to \text{Per}$ and $\text{action}: \text{Per}^* \to A$. With the aid of a diagram, explain how these functions define the behaviour of an agent."

**Model Answer:**

[Note: the question writes $\text{action}: \text{Per}^* \to A$, which is technically the **standard agent** signature (action depends on perception *history*). A *purely* reactive agent has signature $\text{action}: \text{Per} \to A$ — depending only on the *current* percept. Answer for both interpretations to be safe.]

### Function definitions

- **$\text{see}: E \to \text{Per}$** — the agent's **sensor / perception function**. Maps the current environment state $e \in E$ to a percept $\text{see}(e) \in \text{Per}$. Two states can produce the same percept (perceptual aliasing).

- **$\text{action}: \text{Per}^* \to A$** — the agent's **decision function**. Takes the *sequence* of percepts the agent has experienced so far and returns an action $a \in A$.
  (For a *purely* reactive agent: $\text{action}: \text{Per} \to A$ — uses only the most recent percept.)

### Diagram (interaction loop)

```
                        +-------------------+
                        |   ENVIRONMENT     |
                        |   state e ∈ E     |
                        +-----+--------+----+
                              |        ^
                          see(e)       |
                              |    τ(e, a)
                              v        |
                          percept p    | action a ∈ A
                              |        |
                              v        |
                        +-----+--------+----+
                        |      AGENT        |
                        |  action(p₁p₂…pₜ)  |    <-- pure-reactive: action(pₜ)
                        +-------------------+
```

### Behaviour explanation

At each cycle:

1. The environment is in some state $e$.
2. The agent perceives via $\text{see}(e) = p$.
3. (If state-based / standard agent) The new percept is appended to the percept history $p_1 p_2 \ldots p_t$. (If purely reactive, only $p_t$ is retained — no memory.)
4. The agent computes $a = \text{action}(\text{percept-history})$.
5. The agent emits $a$, which the environment's transition function $\tau(e, a)$ uses to produce the next state.
6. Loop.

**Key contrast with state-based agents:** a purely reactive agent has **no internal state / memory** — its action depends only on the most recent percept. State-based agents add an internal state $I$ updated by $\text{next}: I \times \text{Per} \to I$, and decide via $\text{action}: I \to A$. This means state-based agents can solve tasks requiring memory (e.g., navigating a maze), whereas pure-reactive agents cannot.

**Marking hints:**
- 2 marks for the two function signatures + their roles.
- 2 marks for a clear diagram (env ↔ agent loop, see and action arrows).
- 2 marks for explaining the cycle and the percept-history vs current-percept distinction.

**Time target:** 5 min.

---

## Q1(d) [8 marks] — Two main steps of policy iteration

**Question (verbatim):**
> "What are the two main steps involved in the policy iteration algorithm? Elaborate the purpose of each step."

**Model Answer:**

Policy iteration alternates two steps until the policy stops changing:

### Step 1 — Policy Evaluation

**Purpose:** given the current policy $\pi$, compute the **value function** $V^\pi(s)$ — the expected discounted return from each state $s$ if we follow $\pi$ thereafter. Concretely, solve the linear system

$$V^\pi(s) = R(s) + \gamma \sum_{s'} P(s' \mid s, \pi(s)) \cdot V^\pi(s'), \quad \forall s \in S.$$

This is solvable in closed form (it's a linear system in $|S|$ unknowns) or iteratively (apply the Bellman expectation operator until $V$ converges).

### Step 2 — Policy Improvement

**Purpose:** using the freshly-computed $V^\pi$, check whether the policy can be improved. For every state $s$ and every action $a \in A$, compute the action-value:

$$Q^\pi(s, a) = R(s) + \gamma \sum_{s'} P(s' \mid s, a) \cdot V^\pi(s'),$$

then set the new policy $\pi'(s) = \arg\max_a Q^\pi(s, a)$. If at any state $\pi'$ picks a strictly better action, replace $\pi \leftarrow \pi'$.

### Stopping condition

If $\pi'(s) = \pi(s)$ for **every** state $s$, the policy is **stable** — we have converged on the optimal $\pi^* = \pi$ and $V^* = V^\pi$ (this is guaranteed by the Policy Improvement Theorem).

### Why these two steps work

- **Step 1** (evaluation) gives an honest estimate of how good the current policy is.
- **Step 2** (improvement) uses this estimate to greedily upgrade the policy. The Policy Improvement Theorem guarantees that the new policy is *no worse* than the old one, and *strictly better* if any action change occurs.
- Because the policy space is finite (in a finite MDP), and each iteration strictly improves an unstable policy, **convergence is guaranteed in finite iterations**.

**Marking hints (8-mark version):**
- 2 marks for naming each step (Evaluation / Improvement) = 4.
- 2 marks for the equations / closed-form description per step = 4 (or 1 mark each, with 2 marks for the stopping condition / improvement-theorem note).
- Common mistake: confusing this with **value iteration** (which directly applies the Bellman optimality operator without an explicit policy step).

**Time target:** 6 min.

---

# Question 2 (25 marks) — Decision Network with Bayes' Theorem ⭐

**Common setup (verbatim):**

> "A person visits the doctor because he believes that he has the flu. At this particular time of the year, the doctor estimates that 1 out of 1000 persons suffers from the flu. The first thing the doctor examines is whether the person appears to have the standard symptoms of the flu. If the person suffers from the flu, then he will exhibit the symptoms with probability of 0.9, but if he does not have the flu, he may still have these symptoms with probability of 0.05. Then, the doctor can decide to administer a drug that has probability of 0.6 to shorten the sickness period if the person suffers from the flu (if he does not have the flu, the drug has no effect). The cost of administering the drug is \$100. If the sickness period is shortened, the doctor estimates that this is worth \$1000. If the sickness period is not shortened, it is worth nothing."

**Numerical summary** (extract from setup):

- Prior: $P(\text{flu}) = 0.001$, $P(\neg\text{flu}) = 0.999$.
- Symptom likelihood: $P(\text{sym} \mid \text{flu}) = 0.9$, $P(\text{sym} \mid \neg\text{flu}) = 0.05$.
- Drug effect: if flu, $P(\text{shorten} \mid \text{flu}, \text{drug}) = 0.6$. If $\neg$flu, the drug has no effect (no shortening, no negative consequence beyond cost).
- Cost of drug = \$100. Benefit if shortened = \$1000. Benefit if not shortened = \$0.

---

## Q2(a) [3 marks] — 3 node types in a decision network

**Question (verbatim):**
> "What are the three types of nodes in a decision network for this problem?"

**Model Answer:**

The three node types (with shapes):

1. **Chance node (oval/circle).** Random variable with a conditional probability table. Here: `Flu` (with prior 0.001) and `Symptoms` (with $P(\text{sym} \mid \text{flu}) = 0.9$, $P(\text{sym} \mid \neg\text{flu}) = 0.05$).

2. **Decision node (rectangle).** The agent's choice. Here: `Give_Drug` ∈ {Yes, No}.

3. **Utility node (diamond).** Utility as a deterministic function of its parents. Here: `Utility` depends on `Flu`, `Give_Drug`, and (implicitly) the shortening event.

**Marking hints:**
- 1 mark per node type (name + shape + 1-line role).

**Time target:** 3 min.

---

## Q2(b) [8 marks] — Draw the decision network

**Question (verbatim):**
> "Draw the decision network for this problem."

**Model Answer:**

```
            (   Flu?    )                     <-- Chance (oval)
            ( P(flu)=0.001 )
                 |
                 |  (solid arrow: Flu causes Symptoms)
                 v
            ( Symptoms? )                     <-- Chance (oval)
            ( P(sym|flu)=0.9, P(sym|¬flu)=0.05 )
                 |
                 |  (DASHED = info arc — Symptoms observed BEFORE drug decision)
                 v
            +----------------+
            |   Give_Drug?   |                <-- Decision (rectangle)
            |     Y / N      |
            +-------+--------+
                    |
                    v   (solid arrow)
                <  Utility  >                 <-- Utility (diamond)
                    ^
                    |  (solid arrow — Flu directly affects utility,
                    |   because the drug only works if Flu is true)
            (   Flu?    ) ---------------+
```

**Edge list** (write this on the exam to be unambiguous):

| From | To | Type | Reason |
|------|-----|------|--------|
| Flu | Symptoms | solid (causal) | Flu causes symptoms with probability 0.9 |
| Symptoms | Give_Drug | **dashed** (info arc) | Doctor observes symptoms *before* deciding on drug |
| Flu | Utility | solid | Whether the drug benefits depends on actual flu status |
| Give_Drug | Utility | solid | Drug has cost (\$100) and may yield benefit (\$1000) |

**Important note (worth a mark):** there is **no direct edge from Symptoms to Utility**. Symptoms only matter via the doctor's **decision**: they update the posterior $P(\text{flu} \mid \text{sym})$, but symptoms themselves do not change the utility once Flu and Give_Drug are fixed. (The patient's medical reality is what matters, not the diagnostic signal.)

**Marking hints:**
- 8 marks: 3 for node placement (3 chance/decision/utility), 4 for the 4 arrows correctly labelled (1 each), 1 for the dashed info arc on Symptoms→Give_Drug.
- Common mistake: drawing Symptoms→Utility (wrong — symptoms only affect the *decision*).
- Common mistake: missing the info arc (using a solid arrow instead of dashed).

**Time target:** 7 min.

---

## Q2(c) [12 marks] — Expected utility with Bayes' theorem ⭐

**Question (verbatim):**
> "Compute the expected utility of administering the drug and of not administering the drug, if the person appears to have standard symptoms of the flu. Note that you may need to apply Bayes' theorem: $P(A \mid B) = \dfrac{P(B \mid A) \cdot P(A)}{P(B)}$."

### Step 1 — Apply Bayes' theorem to compute $P(\text{flu} \mid \text{sym})$

We need the **posterior** probability of flu given the person has symptoms.

**Compute the marginal $P(\text{sym})$** (denominator) by total probability:

$$P(\text{sym}) = P(\text{sym} \mid \text{flu}) \cdot P(\text{flu}) + P(\text{sym} \mid \neg\text{flu}) \cdot P(\neg\text{flu})$$
$$= (0.9)(0.001) + (0.05)(0.999) = 0.0009 + 0.04995 = \mathbf{0.05085}.$$

**Apply Bayes:**

$$P(\text{flu} \mid \text{sym}) = \frac{P(\text{sym} \mid \text{flu}) \cdot P(\text{flu})}{P(\text{sym})} = \frac{(0.9)(0.001)}{0.05085} = \frac{0.0009}{0.05085} \approx \mathbf{0.0177}.$$

So $P(\text{flu} \mid \text{sym}) \approx 0.0177$ (≈1.77%) and $P(\neg\text{flu} \mid \text{sym}) \approx 0.9823$.

**Sanity check:** posterior > prior (0.0177 > 0.001) — symptoms do increase the probability of flu — but only to about 1.77% because the prior is so low (1 in 1000). This is the classic **base-rate** insight of Bayesian medical reasoning.

### Step 2 — Compute the utility of each (Flu, Drug) outcome

| Flu? | Drug? | What happens | Utility |
|------|-------|-------------|---------|
| Yes (flu) | Yes (drug) | With prob 0.6, shortens → +\$1000 −\$100 = **+\$900**. With prob 0.4, no shortening → 0 −\$100 = **−\$100**. Expected utility given (flu, drug) = $0.6 \cdot 900 + 0.4 \cdot (-100) = 540 - 40 = \mathbf{+500}$. |
| Yes (flu) | No (no drug) | No drug, no benefit, no cost. Utility = **0**. |
| No (¬flu) | Yes (drug) | Drug has no effect on someone without flu, but you still pay the cost. Utility = **−\$100**. |
| No (¬flu) | No (no drug) | Nothing happens. Utility = **0**. |

### Step 3 — Compute EU(give drug | sym) and EU(no drug | sym)

**$EU(\text{give drug} \mid \text{sym})$:**

$$EU(\text{drug} \mid \text{sym}) = P(\text{flu} \mid \text{sym}) \cdot U(\text{flu, drug}) + P(\neg\text{flu} \mid \text{sym}) \cdot U(\neg\text{flu, drug})$$
$$= 0.0177 \cdot (+500) + 0.9823 \cdot (-100)$$
$$= 8.85 - 98.23 = \mathbf{-89.38}.$$

(Equivalent expansion if you prefer to keep the 0.6/0.4 split explicit:)

$$EU(\text{drug} \mid \text{sym}) = 0.0177 \cdot [0.6 \cdot 900 + 0.4 \cdot (-100)] + 0.9823 \cdot (-100)$$
$$= 0.0177 \cdot 500 + 0.9823 \cdot (-100) = 8.85 - 98.23 = \mathbf{-89.38}.$$

**$EU(\text{no drug} \mid \text{sym})$:**

$$EU(\text{no drug} \mid \text{sym}) = P(\text{flu} \mid \text{sym}) \cdot 0 + P(\neg\text{flu} \mid \text{sym}) \cdot 0 = \mathbf{0}.$$

### Final results (boxed)

- $EU(\text{give drug} \mid \text{sym}) \approx \mathbf{-\$89.38}$
- $EU(\text{no drug} \mid \text{sym}) = \mathbf{\$0}$

**Marking hints (12-mark breakdown):**
- ~3 marks for the Bayes calculation ($P(\text{sym}) = 0.05085$, $P(\text{flu} \mid \text{sym}) \approx 0.0177$).
- ~3 marks for setting up the utility table for each (Flu, Drug) combination.
- ~3 marks for $EU(\text{drug})$ with all sub-terms shown.
- ~3 marks for $EU(\text{no drug}) = 0$ + final boxed answers.
- Common mistake: using the *prior* $P(\text{flu}) = 0.001$ instead of the *posterior* (0.0177). The whole point of the question is the Bayes update.
- Common mistake: forgetting to include the −\$100 cost when ¬flu (the drug has no benefit but you still pay).

**Time target:** 12 min.

---

## Q2(d) [2 marks] — Should the doctor administer the drug?

**Question (verbatim):**
> "Should the doctor administer the drug to the person?"

**Model Answer:**

The doctor should **NOT administer the drug**.

**Reasoning:** $EU(\text{no drug}) = \$0 > EU(\text{give drug}) \approx -\$89.38$. Even though the symptoms raise the posterior probability of flu from 0.1% to 1.77% (a 17× increase), the prior is so low that the *expected* benefit of the drug ($0.0177 \cdot \$500 = \$8.85$) does not outweigh the **certain \$100 cost** that is incurred regardless of whether the patient actually has flu.

**Decision-theoretic insight:** this is the classic **base-rate trap** — symptoms feel diagnostic but, against a 0.1% prior, even a "highly informative" test (90% TPR vs 5% FPR) leaves the posterior under 2%. Don't act on small posteriors when the action has high cost and probabilistic benefit.

**Marking hints:**
- 1 mark for the correct decision ("No / don't administer").
- 1 mark for citing the comparison $EU(\text{no drug}) > EU(\text{drug})$ or referring to the cost-benefit asymmetry.

**Time target:** 2 min.

---

# Question 3 (25 marks) — Multi-Agent Systems Grab-Bag

## Q3(a) [5 marks] — MAS for Google Research Football

**Question (verbatim):**
> "In 2019, Google released the Google Research Football Environment where agents aim to master the world's most popular sport—football. … List and briefly explain a few key ideas in multi-agent systems which can be used to build a successful team of agents for football."

**Model Answer (4 ideas, ~1.25 marks each):**

A successful football-team agent stack must blend **fast reactive control** (ball touches in milliseconds) with **strategic team play** (build-up over many seconds). Several MAS ideas from the course apply:

1. **Joint intentions and team-level coordination.** A goal — e.g., a counter-attack — is a *joint commitment* shared by all 11 players. The Cohen-Levesque theory of joint intentions formalises this: each player must adopt the goal, believe their teammates have adopted it, and persist until the goal is jointly achieved or jointly abandoned. In Football, this corresponds to coordinated runs, set-pieces, and pressing schemes.

2. **Reactive + deliberative hybrid architecture.** Each player needs a **reactive layer** (ball control, dribbling, tackling — 60 Hz response) and a **deliberative layer** (positional play, decision to shoot vs. pass — 1–10 Hz). Subsumption-style architectures with priority arbitration work well.

3. **Mutual modelling / opponent modelling.** Each player maintains a model of teammates' positions, intentions, and stamina, and a separate model of opponents' likely moves. This is essential for predicting where a teammate will be in 0.5 s (so a pass is leading them) and where an opponent will block. It corresponds to the "theory of mind" in MAS.

4. **Multi-agent reinforcement learning (MARL).** Each agent uses RL (e.g., MAPPO, IPPO) to improve its policy through self-play against teammates and opponents. The Football paper actually used self-play + curriculum learning to bootstrap competent play. The reward structure (sparse goal reward + shaped intermediate rewards) is itself a mechanism-design choice.

**(Optional 5th)** **Communication via shared ontology.** Even without spoken dialogue, agents share a common encoding of game state (ball position, role assignments — "left winger", "centre back"). In MARL this is implemented via centralised critic / decentralised executor architectures.

**Marking hints:**
- 5 marks: 3-4 named MAS ideas, each with 1-line concept + 1-line application to football.
- Bonus credit for citing concrete techniques (joint intentions, MARL, hybrid architecture).
- Common mistake: listing ideas generically without applying them to football.

**Time target:** 5 min.

---

## Q3(b) [5 marks] — Sub-contracting in Contract Net

**Question (verbatim):**
> "The Contract Net protocol is the most widely studied protocol in cooperative distributed problem solving. Briefly explain sub-contracting in Contract Net and its benefit."

**Model Answer:**

### What is sub-contracting?

In the standard Contract Net, an agent (the **manager**) announces a task; potential **contractors** bid; the manager awards the task to the best bidder; the awarded contractor executes.

**Sub-contracting** is a recursive extension: an awarded contractor that has accepted a task may **itself become a manager** for that task — decomposing it into sub-tasks and announcing those sub-tasks to a sub-network of further contractors. Each sub-contractor may in turn sub-contract further, producing a hierarchical task tree.

In short: **a contractor may, in turn, become a manager for parts of its task**.

### Benefits

1. **Hierarchical task decomposition.** Complex tasks can be broken into smaller sub-tasks without requiring the original manager to know all the details. The decomposition mirrors natural organisational hierarchies (CEO → VP → Director → IC).

2. **Recursive problem-solving / modularity.** The Contract Net protocol works at every level uniformly. The same announcement-bidding-awarding-expediting pattern handles arbitrarily deep tasks.

3. **Scalability.** No single agent needs to know how to solve every part of the task. A regional contractor can leverage local sub-contractors who know specialised resources, capabilities, or pricing.

4. **Local autonomy + load balancing.** Sub-contracting lets agents that are over-committed offload work to others without requiring the original manager to re-plan.

**Concrete example.** Manager LLM ("write a research paper") → sub-contracts "literature review" to specialist A and "experiment design" to specialist B. Specialist A then sub-contracts "search arXiv" and "summarise 20 papers" to lower-level agents. Each level uses Contract Net.

**Marking hints:**
- 2 marks for explaining the recursive contractor-becomes-manager mechanism.
- 2 marks for naming benefits (hierarchical decomposition / scalability / modularity).
- 1 mark for an example or for tying sub-contracting to general CDPS.

**Time target:** 4 min.

---

## Q3(c) [5 marks] — Vickrey for combinatorial auctions

**Question (verbatim):**
> "Briefly explain whether we can apply Vickrey auctions to auctions for bundles of goods (i.e., combinatorial auctions)."

**Model Answer:**

### Short answer

**Yes — the generalisation is the VCG (Vickrey-Clarke-Groves) mechanism**, which preserves Vickrey's truth-telling property when bidders bid on **bundles** of goods rather than single items.

### How VCG generalises Vickrey

In a single-item Vickrey auction, the winner pays the second-highest bid — i.e., the **externality** their winning imposes on others (= the loss in welfare those others suffer because they lost). VCG generalises this:

- **Allocation rule.** Choose the bundle assignment that **maximises total reported value** $\sum_i v_i(\text{bundle}_i)$.
- **Payment rule.** Each winner $i$ pays:

$$p_i = \underbrace{\sum_{j \ne i} v_j^*(\text{without } i)}_{\text{others' welfare without } i} - \underbrace{\sum_{j \ne i} v_j^*(\text{with } i)}_{\text{others' welfare given } i \text{'s allocation}}.$$

That is, $i$'s payment equals the welfare loss inflicted on everyone else by their participation.

### Why VCG is truthful

For each bidder, the payment depends **only on others' bids**, never on the bidder's own bid. So a bidder cannot reduce their payment by misreporting; reporting the true valuation maximises the chance of being included in the welfare-maximising assignment, which is exactly when winning is profitable. Truth-telling is therefore a **(weakly) dominant strategy** — same logic as standard Vickrey, generalised to bundles.

### Practical issues / caveats

1. **Winner Determination Problem (WDP) is NP-hard.** Finding the welfare-maximising bundle assignment over $2^m$ bundles for $n$ bidders is computationally intractable for large auctions. Practical implementations use heuristics, integer-programming relaxations, or restricted bundle structures (XOR-bids, OR-bids).

2. **Low / non-monotonic revenue.** VCG can yield very low revenue compared to other auctions, and adding a bidder can sometimes *decrease* revenue (failure of revenue-monotonicity).

3. **Vulnerable to collusion and shill-bidding.** Truthfulness fails if bidders can collude or submit fake bids.

4. **Computational truthfulness only.** If bidders cannot solve their own optimisation problem (computing $v_i$ for every bundle), they may misreport simply because they cannot evaluate their own values.

### One-line summary

**"Yes, via VCG: each winner pays the externality on others. Same truthfulness logic as Vickrey, but the allocation step is NP-hard — that is the practical bottleneck."**

**Marking hints:**
- 1 mark for "Yes" + naming VCG.
- 2 marks for the externality payment rule.
- 1 mark for the truthfulness argument (own bid doesn't affect own payment).
- 1 mark for the NP-hard WDP caveat.

**Time target:** 5 min.

---

## Q3(d) [5 marks] — Difference between core and Shapley value

**Question (verbatim):**
> "Briefly explain the difference between core and Shapley value."

**Model Answer:**

Both are solution concepts for coalitional games $\langle N, v \rangle$, but they answer **different questions** and differ in structure:

### Comparison table

| Aspect | **Core** | **Shapley value** |
|--------|----------|-------------------|
| Concept | **Stability** — no coalition wants to deviate | **Fairness** — each agent paid by average marginal contribution |
| Type | A **set** of payoff vectors (possibly empty) | A **single** payoff vector (always exists, unique) |
| Conditions | (a) Efficiency: $\sum_i x_i = v(N)$. (b) Coalitional rationality: $\forall S \subseteq N$, $\sum_{i \in S} x_i \ge v(S)$. | $\varphi_i(v) = \sum_{S \subseteq N \setminus \{i\}} \frac{|S|!\,(n-|S|-1)!}{n!} \cdot [v(S \cup \{i\}) - v(S)]$ — average marginal contribution over all $n!$ orderings. |
| Existence | May be **empty** (e.g., 3-player majority game) | Always **exists, is unique** |
| Axioms | Defined by stability constraints | Uniquely characterised by 4 axioms (Efficiency, Symmetry, Dummy, Additivity) |
| Computational | LP feasibility check; finding a core element ≤ poly | $\sum$ over $2^n$ subsets — exponential; approximated via Monte Carlo |
| Interpretation | "No sub-group has incentive to break away" | "Each player is paid in proportion to their contribution" |

### Key insight

The core and Shapley value are **independent** concepts:

- The Shapley value may **not be in the core** (i.e., a fair allocation may be unstable — some coalition wants to defect because the Shapley split overpays a relatively-weak player).
- The core may be **empty even when** Shapley is well-defined (no stable allocation exists, but there's still a unique fair one).
- For **convex games** (super-additive in a strong sense), the Shapley value *is* always in the core — the only "happy" case where stability and fairness coincide.

### Worked numerical example (1-line)

For the 2-player game $v(\{1\}) = 7$, $v(\{2\}) = 13$, $v(\{1,2\}) = 25$:

- **Core** = $\{(x_1, x_2) : 7 \le x_1 \le 12, x_2 = 25 - x_1\}$ — a line segment, non-empty.
- **Shapley** $\varphi_1 = 9.5$, $\varphi_2 = 15.5$ — a single vector.

In this case the Shapley value lies inside the core (since $7 \le 9.5 \le 12$ and $9.5 + 15.5 = 25$).

**Marking hints:**
- 5 marks: 1 for "Core = stability, Shapley = fairness", 1 for "Core is a set, Shapley is a vector", 1 for "Core may be empty, Shapley always exists", 1 for the formula or definition of Shapley, 1 for an insight (e.g., they can disagree).

**Time target:** 4 min.

---

## Q3(e) [5 marks] — Plurality vs Borda count

**Question (verbatim):**
> "Briefly explain the difference between plurality voting procedure and Borda count voting procedure."

**Model Answer:**

Both are rank-aggregation rules that produce a social ranking from individual voters' preference rankings. They differ in **how much of the ranking they use**.

### Plurality

- Each voter casts **one vote** for their **top-ranked candidate only**.
- The candidate with the **most first-place votes wins**.
- Information used: only the top of each voter's ballot. Ranks 2, 3, … are ignored.

### Borda count

- With $m$ candidates, each voter submits a **full ranking**.
- Rank-$i$ on a voter's ballot earns $(m - i)$ points (1st = $m-1$, 2nd = $m-2$, …, last = 0).
- **Sum points across voters**; candidate with most points wins.
- Information used: the **entire ranking** of every voter.

### Worked comparison (the same profile gives different winners)

**Profile (3 candidates A, B, C):** 40% rank $A > B > C$, 35% rank $C > B > A$, 25% rank $B > C > A$.

- **Plurality.** First-place votes: A = 40, C = 35, B = 25 → **Plurality winner = A.**
- **Borda.** Points (3 candidates so 1st = 2, 2nd = 1, 3rd = 0):
  - A: $40 \cdot 2 + 35 \cdot 0 + 25 \cdot 0 = 80$.
  - B: $40 \cdot 1 + 35 \cdot 1 + 25 \cdot 2 = 125$.
  - C: $40 \cdot 0 + 35 \cdot 2 + 25 \cdot 1 = 95$.
  → **Borda winner = B** (the consensus candidate, never first but never last).

### Key differences

| Aspect | Plurality | Borda |
|--------|-----------|-------|
| Info used | Top vote only | Full ranking |
| Tendency | Picks plurality favourite (vote-splitting risk) | Picks broad consensus |
| Manipulation | "Switch to 2nd choice if top can't win" | "Burying" (rank rivals last) |
| IIA (Indep. of Irrelevant Alternatives) | Violates | Violates |
| Pareto property | Satisfies | Satisfies |
| Computational | $O(n)$ per voter | $O(nm)$ per voter |

### One-line summary

**"Plurality counts only first-place votes; Borda awards graded points across the entire ranking. Plurality is simpler and vote-splitting-prone; Borda picks consensus candidates and is more robust but harder to compute and easier to manipulate via burying."**

**Marking hints:**
- 1 mark each: defining plurality, defining Borda, naming a difference (info usage), giving a manipulation pattern, citing a worked-example or the Pareto/IIA observation.

**Time target:** 4 min.

---

# Question 4 (25 marks) — Game Theory on a 3×3 Matrix

## Setup

**Matrix Q4 (3×3):**

|              | B: left  | B: middle | B: right |
|--------------|----------|-----------|----------|
| **A: up**    | (1, −1)  | (−1, 0)   | (2, 0)   |
| **A: middle**| (3, 1)   | (0, 2)    | (1, 1)   |
| **A: down**  | (2, 2)   | (−1, 1)   | (1, −1)  |

In each cell, **first number = A's payoff** (row player), **second number = B's payoff** (column player).

---

## Q4(a) [5 marks] — Dominant strategies

**Question (verbatim):**
> "Identify the dominant strategies (if any) of each player in the payoff matrix. Briefly explain your answer."

**Model Answer:**

### Player A (row): compare {up, middle, down} pairwise across columns

A's payoff rows:
- up:    (1, −1, 2)
- middle: (3, 0, 1)
- down:  (2, −1, 1)

Compare row-by-row:

- **up vs middle:** at left 1 < 3 → middle better; at middle −1 < 0 → middle better; at right 2 > 1 → up better. → Inconsistent → no dominance either way.
- **middle vs down:** at left 3 > 2; at middle 0 > −1; at right 1 = 1. Middle ≥ down everywhere, **strictly** at left and middle → **middle (weakly) dominates down**. Down can be eliminated by iterated dominance.
- **up vs down:** at left 1 < 2; at middle −1 = −1; at right 2 > 1. Inconsistent → no dominance.

→ **A has no overall dominant strategy** (no row dominates *both* others). However, **down is strictly dominated by middle**, so down would be eliminated under iterated dominance.

### Player B (column): compare {left, middle, right} pairwise across rows

B's payoff columns:
- left:   (−1, 1, 2)
- middle: (0, 2, 1)
- right:  (0, 1, −1)

- **left vs middle:** at A=up −1 < 0 → middle better; at A=mid 1 < 2 → middle better; at A=down 2 > 1 → left better. → Inconsistent → no dominance.
- **middle vs right:** at A=up 0 = 0 → tie; at A=mid 2 > 1 → middle better; at A=down 1 > −1 → middle better. **Middle weakly dominates right**.
- **left vs right:** at A=up −1 < 0 → right; at A=mid 1 = 1 → tie; at A=down 2 > −1 → left. Inconsistent → no dominance.

→ **B has no overall dominant strategy.** However, **right is weakly dominated by middle**, so right can be eliminated by iterated weak dominance.

### Final answer

**Neither player has a (weakly or strictly) dominant strategy that dominates ALL other strategies.** However:
- For A, **down ≺ middle** (strictly dominated → eliminable).
- For B, **right ≺ middle** (weakly dominated → eliminable).

**Marking hints:**
- 1 mark for the formal definition of dominance.
- 2 marks for player A's analysis (showing two pair-comparisons + the conclusion).
- 2 marks for player B's analysis.
- Bonus credit for noting the partial-dominance results (down dominated for A, right dominated for B), even though neither row/column dominates everything.

**Time target:** 5 min.

---

## Q4(b) [8 marks] — Nash equilibria

**Question (verbatim):**
> "Identify which strategy pairs (if any) in the payoff matrix are in Nash equilibrium. Briefly explain your answer."

**Model Answer:**

A cell $(s_A, s_B)$ is a **(pure-strategy) Nash equilibrium** iff neither player can unilaterally deviate to a strictly higher payoff.

**Method:** for each cell, check (i) is A's payoff the column-max for that column? and (ii) is B's payoff the row-max for that row?

### Column maxima for A

- col-left:  A-payoffs (1, **3**, 2). Max = 3 at middle.
- col-middle: A-payoffs (−1, **0**, −1). Max = 0 at middle.
- col-right: A-payoffs (**2**, 1, 1). Max = 2 at up.

### Row maxima for B

- row-up:    B-payoffs (−1, **0**, **0**). Max = 0 at middle and right (tie).
- row-middle: B-payoffs (1, **2**, 1). Max = 2 at middle.
- row-down:  B-payoffs (**2**, 1, −1). Max = 2 at left.

### Check each of the 9 cells

| Cell | Payoff | A's row best in col? | B's col best in row? | NE? |
|------|--------|---------------------|----------------------|-----|
| (up, left) | (1, −1) | A col-left max = 3 at middle → **deviate** | — | ❌ |
| (up, middle) | (−1, 0) | A col-middle max = 0 at middle → **deviate** | — | ❌ |
| **(up, right)** | (2, 0) | A col-right max = 2 at up → ✓ stay | B row-up max = 0 at middle and right (tied) → ✓ weakly stay | **✅ NE (weak)** |
| (middle, left) | (3, 1) | A col-left max = 3 at middle → ✓ stay | B row-mid max = 2 at middle → **deviate** | ❌ |
| **(middle, middle)** | (0, 2) | A col-middle max = 0 at middle → ✓ stay | B row-mid max = 2 at middle → ✓ stay | **✅ NE** |
| (middle, right) | (1, 1) | A col-right max = 2 at up → **deviate** | — | ❌ |
| (down, left) | (2, 2) | A col-left max = 3 at middle → **deviate** | — | ❌ |
| (down, middle) | (−1, 1) | A col-middle max = 0 at middle → **deviate** | — | ❌ |
| (down, right) | (1, −1) | A col-right max = 2 at up → **deviate** | — | ❌ |

### Result

**Two pure-strategy Nash equilibria:**
1. **(up, right) = (2, 0)** — weak NE because B is indifferent between middle and right when A plays up.
2. **(middle, middle) = (0, 2)** — strict NE; both players strictly prefer their action.

**Marking hints:**
- 8 marks: ~3 for the row/column maxima setup, ~3 for systematically checking all 9 cells, ~2 for naming both NEs (and noting the weak vs. strict distinction).
- Common mistake: missing the (up, right) NE because of the B-tie. Check weak NE conditions explicitly.
- Common mistake: claiming (down, left) = (2, 2) is an NE (A wants to deviate to middle for payoff 3).

**Time target:** 9 min.

---

## Q4(c) [7 marks] — Pareto optimal outcomes

**Question (verbatim):**
> "Identify which outcomes in the payoff matrix are Pareto optimal. Briefly explain your answer."

**Model Answer:**

A cell $c$ is **Pareto optimal** iff no other cell $c'$ has $u_A(c') \ge u_A(c)$ AND $u_B(c') \ge u_B(c)$ with at least one inequality strict. Pair-compare every cell against every other.

### Per-cell analysis

I'll list the payoffs and check if any other cell weakly dominates.

| Cell | Payoff | Pair-comparison | PO? |
|------|--------|-----------------|-----|
| (up, left) | (1, −1) | (middle, left)=(3,1): A 3>1 AND B 1>−1 → strictly dominates. | ❌ |
| (up, middle) | (−1, 0) | (up, right)=(2,0): A 2>−1 AND B 0=0 → strictly dominates. | ❌ |
| **(up, right)** | (2, 0) | Best A in matrix vs cells with B≥0: (mid,L)=(3,1) — A 3>2 AND B 1>0 → strictly dominates → NOT PO. | ❌ |
| **(middle, left)** | (3, 1) | Cells with A≥3: only this one. Cells with B≥1 AND A≥3: none. **Not dominated.** | **✅ PO** |
| **(middle, middle)** | (0, 2) | Cells with B≥2: only this one. So no cell dominates. **Not dominated.** | **✅ PO** |
| (middle, right) | (1, 1) | (mid, left)=(3,1): A 3>1, B 1=1 → strictly dominates. | ❌ |
| **(down, left)** | (2, 2) | Cells with B≥2: (mid, mid)=(0,2) — A 0<2, no. (down, left)=(2,2) — itself. **Not dominated.** | **✅ PO** |
| (down, middle) | (−1, 1) | (mid, left)=(3,1): A 3>−1, B 1=1 → strictly dominates. | ❌ |
| (down, right) | (1, −1) | (up, right)=(2,0): A 2>1, B 0>−1 → strictly dominates. | ❌ |

### Result

**Three Pareto optimal outcomes:**
- **(middle, left) = (3, 1)** — the highest A-payoff in the matrix.
- **(middle, middle) = (0, 2)** — the highest B-payoff in the matrix.
- **(down, left) = (2, 2)** — the highest social-welfare cell (tied), with the most balanced payoffs.

**Sanity check (Pareto frontier intuition):** PO cells should trace the "northeast frontier" — each is unbeaten on at least one dimension. (3,1), (2,2), (0,2) trace from "high A, low B" → "balanced" → "low A, high B".

**Marking hints:**
- 7 marks: ~1 for the definition, ~2 for showing pair-comparisons that exclude the 6 dominated cells, ~3 for correctly identifying all 3 PO outcomes, ~1 for a sanity-check / frontier observation.
- Common mistake: missing one of the three PO outcomes (often (down, left) is overlooked).
- Common mistake: claiming (up, right)=(2,0) is PO — it is dominated by (middle, left)=(3,1).

**Time target:** 8 min.

---

## Q4(d) [5 marks] — Social-welfare maximisers

**Question (verbatim):**
> "Identify which outcomes in the payoff matrix maximize social welfare. Briefly explain your answer."

**Model Answer:**

**Social welfare** of cell $c$ = $u_A(c) + u_B(c)$. Compute the sum for every cell and pick the maximum.

| Cell | Sum |
|------|-----|
| (up, left) | $1 + (-1) = 0$ |
| (up, middle) | $-1 + 0 = -1$ |
| (up, right) | $2 + 0 = 2$ |
| **(middle, left)** | $3 + 1 = \mathbf{4}$ |
| (middle, middle) | $0 + 2 = 2$ |
| (middle, right) | $1 + 1 = 2$ |
| **(down, left)** | $2 + 2 = \mathbf{4}$ |
| (down, middle) | $-1 + 1 = 0$ |
| (down, right) | $1 + (-1) = 0$ |

### Result

**Two outcomes tie for maximum social welfare = 4:**
- **(middle, left) = (3, 1)** — A-favoured but jointly best.
- **(down, left) = (2, 2)** — egalitarian tie; the only "fair" SW-max cell.

Both are Pareto optimal (consistent — SW maxima are always PO). Notice that **neither** SW-maximiser is the **Nash equilibrium**: the NEs are (up, right)=(2,0)→SW=2 and (middle, middle)=(0,2)→SW=2. This is a classic illustration of the **price of anarchy**: rational self-interested play yields SW=2, while cooperative play could achieve SW=4.

**Marking hints:**
- 5 marks: 1 for stating the SW formula, 2 for computing all 9 sums, 2 for naming both maxima and noting the tie.
- Common mistake: reporting only one SW-max (the question implicitly invites listing all maxima — a tie is normal).
- Common mistake: confusing SW-max with NE (they're often different cells).

**Time target:** 5 min.

---

# End-of-paper checklist (last 5 minutes)

- [ ] Q2(c): used the **posterior** $P(\text{flu} \mid \text{sym}) = 0.0177$, NOT the prior 0.001.
- [ ] Q2(c): EU(give drug) ≈ −89.38, EU(no drug) = 0.
- [ ] Q2(d): "Don't administer" — cite the EU comparison.
- [ ] Q4(b): both NEs listed: (up, right) weak + (middle, middle) strict.
- [ ] Q4(c): all 3 PO cells listed: (middle, left), (middle, middle), (down, left).
- [ ] Q4(d): both SW-max cells listed: (middle, left) and (down, left), tied at 4.
- [ ] Matriculation number on every page.
