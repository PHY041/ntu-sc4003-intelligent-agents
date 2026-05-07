---
title: "SC4003 — AY2122 Past Year Paper (with Model Answers)"
subtitle: "For practice — attempt before checking answers"
geometry: margin=0.7in
fontsize: 11pt
mainfont: "Helvetica"
header-includes:
  - \usepackage{fancyhdr}
  - \pagestyle{fancy}
  - \fancyhead[L]{SC4003 PYP — AY2122 Model Answers}
  - \fancyhead[R]{\thepage}
---

# Instructions
- Cover the **Model Answer** column when attempting; only check after you finish.
- Time target: **2 hours total** (~30 min/Q).
- Closed-book, calculator allowed.
- This paper has the **19-mark policy iteration drill** (Q2(b)) — do this last only if you're comfortable with it; otherwise do it second.

**Marks summary:** Q1 = 25, Q2 = 25, Q3 = 25, Q4 = 25 → **100 total.**

---

# Question 1 (25 marks)

## Q1(a) [3 marks] — Decision network node types

**Question (verbatim):**
> "What are the three types of nodes in a decision network?"

**Model Answer:**

The three types of nodes are:

1. **Chance node** (drawn as an **oval / circle**) — represents a random variable. Each chance node has a **conditional probability table (CPT)** giving the probability of each value given its parents.

2. **Decision node** (drawn as a **rectangle**) — represents a choice the agent must make (an action / decision variable). The agent picks the value that maximises expected utility.

3. **Utility node** (drawn as a **diamond**) — represents the agent's utility function. Its value is a deterministic function of its parents (a utility table).

**Marking hints:**
- Examiner wants: name + shape + 1-line role.
- Common mistake: forgetting "utility is a function of parents", or omitting the shape.

**Time target:** 3 min.

---

## Q1(b) [4 marks] — Achievement vs maintenance tasks

**Question (verbatim):**
> "Two most common types of tasks for agents to perform are *achievement tasks* and *maintenance tasks*. Explain what these two types of tasks are."

**Model Answer:**

- **Achievement task.** Specified by a **goal set** $G \subseteq E$ of "good" environment states. The agent succeeds on a run iff the run **reaches at least one state in $G$**. Formally: agent's task is *"bring about a state $g \in G$"*.
  *Example:* a delivery robot whose goal is "package is in room 3" — succeeds the moment that state is reached.

- **Maintenance task.** Specified by a **bad set** $B \subseteq E$ of "to-be-avoided" states. The agent succeeds iff the run **never visits any state in $B$**. Formally: *"forever keep the world out of $B$"*.
  *Example:* a thermostat agent whose task is "temperature never exceeds 80°F" — succeeds as long as no run-state has T>80.

**One-line slogan to remember:** "Achievement = reach a good state; maintenance = avoid bad states forever."

**Marking hints:**
- Both definitions must mention the relevant set ($G$ or $B$).
- Adding an example often earns the last mark.

**Time target:** 3 min.

---

## Q1(c) [6 marks] — Static vs dynamic environments + key property

**Question (verbatim):**
> "Environments can be characterized as static vs. dynamic. Describe what these environment properties are. In addition, indicate the key property that an intelligent agent needs to achieve in a dynamic environment."

**Model Answer:**

- **Static environment.** The environment **does not change** while the agent is deliberating. The state at the moment the agent commits to an action is the same state that existed when it began deliberating. *Example:* chess (the board doesn't change while you think).

- **Dynamic environment.** The environment **can change** during the agent's deliberation: while the agent is computing what to do, exogenous processes (other agents, physical processes, time) may alter the state. *Example:* driving a car — other cars and pedestrians keep moving while the agent decides.

- **Key property required in a dynamic environment: REACTIVITY.** A reactive agent **maintains an ongoing interaction with its environment and responds in a timely fashion to changes** that occur in it. Without reactivity, by the time the agent finishes deliberating, its plan may already be obsolete.

**(Bonus 1-line for a 6-mark answer)** A purely deliberative architecture is unsuitable for dynamic environments; in practice we use **hybrid (reactive + deliberative) architectures** (e.g., subsumption-style reactive layer + goal-directed planning layer).

**Marking hints:**
- 2 marks for static def, 2 for dynamic def, 2 for naming "reactivity / reactive" as the key property.
- Mentioning "timeliness" / "respond to changes" is what earns the reactive mark.

**Time target:** 5 min.

---

## Q1(d) [12 marks] — Agent runs + expected utility

**Question (verbatim):**
> "Consider the environment $\text{Env}_1 = \langle E, e_0, \tau \rangle$ defined as follows:
>
> $E = \{e_0, e_1, e_2, e_3, e_4, e_5, e_6\}$
> $\tau(e_0, a_0) = \{e_1, e_2\}$
> $\tau(e_0, a_1) = \{e_2, e_3\}$
> $\tau(e_1, a_2) = \{e_3\}$
> $\tau(e_2, a_3) = \{e_4, e_5\}$
> $\tau(e_3, a_4) = \{e_2, e_6\}$
>
> Two possible agents:
> $Ag_1(e_0) = a_0,\ Ag_1(e_1) = a_2,\ Ag_1(e_2) = a_3$
> $Ag_2(e_0) = a_1,\ Ag_2(e_2) = a_3,\ Ag_2(e_3) = a_4$
>
> $|r|$ gives the total number of states in a run $r$. Probabilities and utility:
> $P(r\,|\,Ag_1, \text{Env}_1) = \dfrac{|r|}{9}$, $\quad P(r\,|\,Ag_2, \text{Env}_1) = \dfrac{|r|}{17}$, $\quad U(r) = 10 - |r|$.
> [OCR uncertain on the exact form of the $P$ formulas — the printed paper is partially illegible. The formulas above are the natural normalisation that makes $\sum_r P(r) = 1$ for each agent given the run lengths derived below. Method below is general and unaffected by the exact normalising constant.]
>
> (i) Write down all possible runs for $Ag_1$ and $Ag_2$. (6 marks)
> (ii) Calculate the expected utility for $Ag_1$ and $Ag_2$. Which one is optimal w.r.t. $\text{Env}_1$ and $U$? (6 marks)"

### Model Answer

#### (i) Enumerating all runs

**Method:** trace from $e_0$, apply $Ag_i(\text{state})$, branch on every non-deterministic $\tau$, terminate when the agent has no action defined for the current state.

**$Ag_1$ runs.** From $e_0$, $Ag_1$ takes $a_0$, so $\tau(e_0, a_0) = \{e_1, e_2\}$ — branch:

- Branch $e_0 \xrightarrow{a_0} e_1$: $Ag_1(e_1) = a_2$, $\tau(e_1, a_2) = \{e_3\}$ (single successor). At $e_3$ no $Ag_1$ action is defined → terminate.
  - **$r_1^{Ag_1} = (e_0, a_0, e_1, a_2, e_3)$**, $|r| = 3$.
- Branch $e_0 \xrightarrow{a_0} e_2$: $Ag_1(e_2) = a_3$, $\tau(e_2, a_3) = \{e_4, e_5\}$ — branch:
  - **$r_2^{Ag_1} = (e_0, a_0, e_2, a_3, e_4)$**, $|r| = 3$. (No $Ag_1$ action at $e_4$.)
  - **$r_3^{Ag_1} = (e_0, a_0, e_2, a_3, e_5)$**, $|r| = 3$. (No $Ag_1$ action at $e_5$.)

→ **$Ag_1$ has 3 possible runs**, each with $|r| = 3$.

**$Ag_2$ runs.** From $e_0$, $Ag_2$ takes $a_1$, so $\tau(e_0, a_1) = \{e_2, e_3\}$ — branch:

- Branch $e_0 \xrightarrow{a_1} e_2$: $Ag_2(e_2) = a_3$, $\tau(e_2, a_3) = \{e_4, e_5\}$:
  - **$r_1^{Ag_2} = (e_0, a_1, e_2, a_3, e_4)$**, $|r| = 3$.
  - **$r_2^{Ag_2} = (e_0, a_1, e_2, a_3, e_5)$**, $|r| = 3$.
- Branch $e_0 \xrightarrow{a_1} e_3$: $Ag_2(e_3) = a_4$, $\tau(e_3, a_4) = \{e_2, e_6\}$:
  - Sub-branch to $e_2$: $Ag_2(e_2) = a_3$, $\tau(e_2, a_3) = \{e_4, e_5\}$:
    - **$r_3^{Ag_2} = (e_0, a_1, e_3, a_4, e_2, a_3, e_4)$**, $|r| = 4$.
    - **$r_4^{Ag_2} = (e_0, a_1, e_3, a_4, e_2, a_3, e_5)$**, $|r| = 4$.
  - Sub-branch to $e_6$: no $Ag_2$ action at $e_6$ → terminate.
    - **$r_5^{Ag_2} = (e_0, a_1, e_3, a_4, e_6)$**, $|r| = 3$.

→ **$Ag_2$ has 5 possible runs**: three of length 3 and two of length 4.

**Sanity check on lengths:** $\sum_r |r|$ for $Ag_1 = 3+3+3 = 9$ (matches the "/9" denominator). $\sum_r |r|$ for $Ag_2 = 3+3+4+4+3 = 17$ (matches the "/17" denominator).

#### (ii) Expected utilities

Recall $U(r) = 10 - |r|$, so $U(\text{length 3}) = 7$ and $U(\text{length 4}) = 6$.

**$Ag_1$:** all 3 runs have $|r|=3$, $P(r) = |r|/9 = 3/9 = 1/3$.

$$EU(Ag_1) = \sum_{r} P(r) \cdot U(r) = 3 \cdot \tfrac{1}{3} \cdot 7 = \mathbf{7}.$$

(Sanity check: $\sum_r P(r) = 3 \cdot 1/3 = 1$ ✓.)

**$Ag_2$:** 5 runs. $P(r) = |r|/17$.

| Run | $|r|$ | $P(r) = |r|/17$ | $U(r) = 10-|r|$ | $P \cdot U$ |
|-----|------|-----------------|-----------------|-------------|
| $r_1^{Ag_2}$ | 3 | 3/17 | 7 | 21/17 |
| $r_2^{Ag_2}$ | 3 | 3/17 | 7 | 21/17 |
| $r_3^{Ag_2}$ | 4 | 4/17 | 6 | 24/17 |
| $r_4^{Ag_2}$ | 4 | 4/17 | 6 | 24/17 |
| $r_5^{Ag_2}$ | 3 | 3/17 | 7 | 21/17 |
| **Sum** | | **17/17 = 1** ✓ | | $\mathbf{111/17 \approx 6.53}$ |

So $EU(Ag_2) = 111/17 \approx \mathbf{6.53}$.

**Comparison:** $EU(Ag_1) = 7 > EU(Ag_2) \approx 6.53$.

→ **$Ag_1$ is optimal** with respect to $\text{Env}_1$ and $U$.

**Intuition:** $Ag_2$ can run into the longer cycle through $e_3 \to e_2$, which yields lower utility (since $U$ decreases with run length). $Ag_1$ avoids that cycle entirely.

**Marking hints:**
- (i) 6 marks: 3 for $Ag_1$'s runs (1 per run), 3 for $Ag_2$'s 5 runs (≈0.6 each, so list all 5).
- (ii) 6 marks: 2 for $EU(Ag_1)$, 2 for $EU(Ag_2)$, 2 for the comparison + naming the optimal agent.
- Common mistake: missing the $e_3 \to e_2$ recurrence in $Ag_2$ (drops 2 runs).

**Time target:** 12 min.

---

# Question 2 (25 marks) — Policy Iteration on a 2-state MDP ⭐

**Common setup (verbatim):**

> "An agent inhabits a world with two states, $S$ and $S'$. It can perform one of two actions, $a$ and $b$. Action $a$ does nothing, and action $b$ flips from one state to the other state.
>
> Consider this world as a Markov Decision Process (MDP). The reward of each state is as follows: $R(S) = 3$, and $R(S') = 2$.
>
> Set the discount factor $\gamma = 0.5$.
>
> Apply the policy iteration algorithm to determine the optimal policy. Assume that the initial policy has action $a$ in both states."

**Transition model (deterministic):**
- $P(S \mid S, a) = 1$, $P(S' \mid S', a) = 1$ (action $a$ stays — self-loop).
- $P(S' \mid S, b) = 1$, $P(S \mid S', b) = 1$ (action $b$ flips).

## Q2(a) [6 marks] — The two main steps

**Question (verbatim):**
> "What are the two main steps involved in the policy iteration algorithm? Elaborate the purpose of each step."

**Model Answer:**

Policy iteration alternates two steps until the policy stops changing:

### Step 1 — Policy Evaluation

**Purpose:** given the **current policy** $\pi$, compute the value function $V^\pi(s)$ — the expected discounted return when starting in state $s$ and acting according to $\pi$ thereafter.

**Equation (Bellman equation for a fixed policy):**

$$V^\pi(s) = R(s) + \gamma \sum_{s'} P(s' \mid s, \pi(s)) \cdot V^\pi(s').$$

This is a linear system in $|S|$ unknowns; solve algebraically (or iterate to a fixed point).

### Step 2 — Policy Improvement

**Purpose:** using the freshly-computed $V^\pi$, decide whether the policy can be improved by switching the action in any state. For each $s$, compute the action-value $Q$ for every action $a$:

$$Q^\pi(s, a) = R(s) + \gamma \sum_{s'} P(s' \mid s, a) \cdot V^\pi(s'),$$

and set the new policy $\pi'(s) = \arg\max_a Q^\pi(s, a)$.

### Stopping rule

If $\pi' = \pi$ (no state's action changes), we have **converged**: $\pi^* = \pi$ and $V^* = V^\pi$. Otherwise replace $\pi \leftarrow \pi'$ and go back to Step 1.

**Marking hints:**
- 2 marks for naming each step + 1 mark each for stating the purpose precisely (4 marks).
- 2 marks for mentioning the stopping condition / Bellman equation / $\arg\max_a Q$.
- Common mistake: confusing this with **value iteration** (which doesn't have an explicit policy step).

**Time target:** 5 min.

---

## Q2(b) [19 marks] — Show every iteration; find the optimal policy ⭐

**Question (verbatim):**
> "Show each step in full during each iteration. What is the optimal policy?"

### Initial policy

$\pi_0(S) = a$, $\pi_0(S') = a$.

---

### **ITERATION 1**

#### Step 1 — Policy Evaluation under $\pi_0 = (a, a)$

Both states use action $a$ (self-loop), so:

$$V^{\pi_0}(S) = R(S) + \gamma \cdot V^{\pi_0}(S) = 3 + 0.5 \cdot V^{\pi_0}(S).$$

Isolating: $V(S) - 0.5\,V(S) = 3 \Rightarrow 0.5\,V(S) = 3 \Rightarrow$ **$V^{\pi_0}(S) = 6$**.

Similarly:

$$V^{\pi_0}(S') = R(S') + \gamma \cdot V^{\pi_0}(S') = 2 + 0.5 \cdot V^{\pi_0}(S') \Rightarrow$$ **$V^{\pi_0}(S') = 4$**.

(Self-loop trick: $V = R / (1 - \gamma)$. So $V(S) = 3/0.5 = 6$ and $V(S') = 2/0.5 = 4$.)

#### Step 2 — Policy Improvement under $V^{\pi_0}$

**At state $S$:**

- $Q(S, a) = R(S) + \gamma \cdot V(S) = 3 + 0.5 \cdot 6 = \mathbf{6}.$
- $Q(S, b) = R(S) + \gamma \cdot V(S') = 3 + 0.5 \cdot 4 = \mathbf{5}.$
- $\arg\max = a$. → $\pi_1(S) = a$ (no change).

**At state $S'$:**

- $Q(S', a) = R(S') + \gamma \cdot V(S') = 2 + 0.5 \cdot 4 = \mathbf{4}.$
- $Q(S', b) = R(S') + \gamma \cdot V(S) = 2 + 0.5 \cdot 6 = \mathbf{5}.$
- $\arg\max = b$. → $\pi_1(S') = b$ (**CHANGE!** flipped from $a$ to $b$).

**New policy:** $\pi_1 = (\pi_1(S) = a,\ \pi_1(S') = b)$. Policy changed → continue.

---

### **ITERATION 2**

#### Step 1 — Policy Evaluation under $\pi_1 = (a, b)$

At $S$: $\pi_1(S) = a$ (self-loop), so

$$V^{\pi_1}(S) = 3 + 0.5 \cdot V^{\pi_1}(S) \Rightarrow V^{\pi_1}(S) = 6.$$

At $S'$: $\pi_1(S') = b$ (flips $S' \to S$), so

$$V^{\pi_1}(S') = R(S') + \gamma \cdot V^{\pi_1}(S) = 2 + 0.5 \cdot 6 = \mathbf{5}.$$

So $V^{\pi_1}(S) = 6$, $V^{\pi_1}(S') = 5$.

#### Step 2 — Policy Improvement under $V^{\pi_1}$

**At state $S$:**

- $Q(S, a) = 3 + 0.5 \cdot V(S) = 3 + 0.5 \cdot 6 = \mathbf{6}.$
- $Q(S, b) = 3 + 0.5 \cdot V(S') = 3 + 0.5 \cdot 5 = \mathbf{5.5}.$
- $\arg\max = a$. → $\pi_2(S) = a$ (no change).

**At state $S'$:**

- $Q(S', a) = 2 + 0.5 \cdot V(S') = 2 + 0.5 \cdot 5 = \mathbf{4.5}.$
- $Q(S', b) = 2 + 0.5 \cdot V(S) = 2 + 0.5 \cdot 6 = \mathbf{5}.$
- $\arg\max = b$. → $\pi_2(S') = b$ (no change).

**New policy:** $\pi_2 = (a, b)$. Same as $\pi_1$ → **CONVERGED**.

---

### Final answer

| State | $\pi^*$ | $V^*$ |
|-------|---------|-------|
| $S$   | $a$ (do nothing) | **6** |
| $S'$  | $b$ (flip)        | **5** |

**Optimal policy: $\pi^*(S) = a,\ \pi^*(S') = b$.** Optimal values: $V^*(S) = 6$, $V^*(S') = 5$.

**Intuition:** at $S$ (reward 3) the agent prefers to stay (self-loop accumulates the high reward). At $S'$ (reward 2) the agent prefers to flip back to $S$ to access the higher reward.

**Marking hints (19-mark breakdown — likely):**
- ~3 marks for stating the initial policy and writing the Bellman equations.
- ~5 marks for Iteration 1 evaluation (correct $V(S)=6$, $V(S')=4$, with self-loop algebra shown).
- ~5 marks for Iteration 1 improvement (all 4 $Q$-values + identifying $\pi(S')=b$ as a change).
- ~4 marks for Iteration 2 (showing convergence: $V(S')$ updates to 5, then policy unchanged).
- ~2 marks for the final boxed $\pi^*$ and $V^*$.

**Common pitfalls:**
- Forgetting the self-loop algebra at $S$ in iteration 2 ($V(S)$ stays at 6, doesn't update because $\pi(S)$ is still $a$).
- Stopping after iteration 1 (you must run iteration 2 to verify policy convergence).
- Confusing "policy unchanged" (correct stop) with "$V$ unchanged" (wrong stop — values can shift even if policy is fixed).

**Time target:** 20 min for full Q2(b).

---

# Question 3 (25 marks) — Multi-Agent Systems Grab-Bag

## Q3(a) [5 marks] — MAS for post-pandemic supply chain

**Question (verbatim):**
> "COVID-19 has disrupted supply chains around the world. Two years into the pandemic, the global supply chain continues to sputter and break down. Each day comes news of choked ports, out-of-place shipping containers, record freight rates, and other problems that cause disruption and defy easy answer. List and briefly explain a few key ideas in multi-agent systems which can be used to improve the currently disrupted global supply chain in a post-pandemic world."

**Model Answer (4 ideas, ~1.25 marks each):**

Several ideas from the course apply directly to a disrupted global supply chain, where shippers, ports, freight forwarders, warehouses and customs authorities are autonomous, self-interested agents that must coordinate under high uncertainty:

1. **Negotiation via Contract Net & auctions for resource allocation.** Container slots, warehouse space and trucking capacity are scarce post-pandemic. We can model port-yard managers as "managers" announcing tasks ("move this container by Friday"), and trucking firms as "contractors" bidding based on their marginal cost. Combinatorial auctions can allocate **bundles** of slots (e.g., truck + warehouse + customs window) to the bidder that values them most.

2. **Coalition formation (Shapley / core).** Smaller exporters can form coalitions to charter a shared vessel, splitting the cost via Shapley value (fair share by marginal contribution) so the allocation is in the **core** (no sub-group has incentive to break away). This restores load efficiency when big carriers cancel routes.

3. **Mechanism design & incentive-compatibility.** Because shippers strategically misreport demand to grab scarce slots, the allocation mechanism (e.g., **VCG / Vickrey-Clarke-Groves**) must make truthful reporting a dominant strategy. This stabilises the market when capacity is volatile.

4. **Reactive + deliberative hybrid architecture with learning.** Agents need fast reactive response to sudden disruptions (port closures, blank sailings) AND deliberative re-planning of multi-leg routes. Reinforcement learning agents can learn demand-forecasting policies that **adapt online** as conditions shift, instead of relying on stale pre-pandemic equilibrium plans.

**(Optional 5th)** **Communication via shared ontology.** Heterogeneous TMS / WMS / customs systems must agree on a common semantic representation (FIPA-ACL-style messages) so that bids and tasks are interpretable across parties.

**Marking hints:**
- 5 marks: 3-4 well-named MAS ideas, each with a 1-line MAS concept + 1-line mapping to supply chain.
- Avoid generic marketing language; **name the technical mechanism** (Contract Net, VCG, Shapley, RL) and tie it to the supply-chain pain point.
- Common mistake: listing ideas without applying them to the supply-chain context.

**Time target:** 5 min.

---

## Q3(b) [5 marks] — Main steps of Contract Net

**Question (verbatim):**
> "The Contract Net protocol is the most widely studied protocol in cooperative distributed problem solving. Describe the main steps of the Contract Net."

**Model Answer (5 stages — verbatim memorisation):**

1. **Recognition.** An agent (the *manager*) recognises that it has a task it cannot — or does not wish to — perform alone (capability mismatch, resource constraint, time pressure).

2. **Announcement.** The manager broadcasts a **task announcement** to potential contractors. The announcement specifies:
   - **Eligibility specification** (who may bid),
   - **Task description** (what to do),
   - **Bid specification** (format / contents of an acceptable bid),
   - **Expiration time** (deadline for bids).

3. **Bidding.** Each potential contractor evaluates the announcement against its own capabilities and current commitments. It may **submit a bid** (cost, completion time) or remain silent.

4. **Awarding.** The manager evaluates received bids and awards the contract to the best bidder. Loser bids are discarded; the winner receives a contract.

5. **Expediting.** The chosen contractor performs the task and reports the result back to the manager.

**Roles:** *Manager* announces and awards; *contractor* bids and executes.

**Marking hints:**
- 5 stages × 1 mark each. Keep names crisp: "Recognition / Announcement / Bidding / Awarding / Expediting."
- Common mistake: collapsing "announcement" and "bidding" into one step.

**Time target:** 4 min.

---

## Q3(c) [5 marks] — Why Vickrey auctions are truthful

**Question (verbatim):**
> "Briefly explain why Vickrey auctions are truthful."

**Model Answer:**

In a **Vickrey** (second-price sealed-bid) auction, the highest bidder wins but pays the **second-highest** bid. Bidding one's true value $v$ is a **(weakly) dominant strategy**, shown by 3-case analysis on bid $b$ vs. true value $v$:

**Case $b > v$ (overbid).** Two sub-cases:
- If you'd already win at $b = v$: outcome unchanged (price still = 2nd-highest, independent of your bid).
- If you newly win because of overbid AND the 2nd-highest exceeds $v$: you pay > $v$, so utility $= v - \text{2nd-highest} < 0$. Truthful bid would have given utility $= 0$ (you'd lose).
→ Overbidding is **strictly worse** in some scenarios, never better.

**Case $b < v$ (underbid).**
- If you'd already lose at $b = v$: outcome unchanged.
- If you newly lose because of underbid AND the 2nd-highest is in $[b, v)$: you forgo positive utility $= v - \text{2nd-highest} > 0$.
→ Underbidding is **strictly worse** in some scenarios, never better.

**Case $b = v$ (truthful).** Always at least as good as any deviation; sometimes strictly better.

∴ $b = v$ **weakly dominates** all other bids → truth-telling is a (weakly) dominant strategy → **Vickrey is truthful**.

**Key insight (one-liner for marking):** "The price you pay is determined by *others' bids*, not your own — so you can't influence the price by manipulating $b$, only whether you win. Reporting $v$ exactly maximises the chance of winning whenever the price is $\le v$."

**Marking hints:**
- 5 marks: 1 for stating the rule, 1.5 each for the $b > v$ and $b < v$ cases, 1 for the conclusion.
- Common mistake: skipping the case analysis and just asserting "it is truthful".

**Time target:** 5 min.

---

## Q3(d) [5 marks] — Stability and fairness of a coalition structure

**Question (verbatim):**
> "Coalitional games model scenarios where agents can benefit from cooperation. When agents join coalitions, a coalition structure is formed. Explain the concept of stability and fairness of a coalition structure."

**Model Answer:**

A **coalitional game** is $\langle N, v \rangle$ where $v: 2^N \to \mathbb{R}$ assigns a value to every subset $S \subseteq N$ (with $v(\emptyset) = 0$). When the agents partition into coalitions, two questions arise: *will the structure hold together?* (stability) and *how should the value be split?* (fairness).

### Stability — captured by the **Core**

A payoff vector $x = (x_1, \ldots, x_n)$ is in the **core** iff:

- (a) **Efficiency:** $\sum_i x_i = v(N)$ — the grand coalition's value is fully distributed.
- (b) **Coalitional rationality:** $\forall S \subseteq N$, $\sum_{i \in S} x_i \ge v(S)$ — no sub-coalition can profitably defect.

If the core is **non-empty**, no group of players has incentive to break away → the coalition structure is *stable*. The core may be **empty**, in which case any allocation is unstable.

### Fairness — captured by the **Shapley value**

The Shapley value $\varphi_i(v)$ pays each agent their **average marginal contribution** over all $n!$ orderings:

$$\varphi_i(v) = \sum_{S \subseteq N \setminus \{i\}} \frac{|S|! \cdot (n - |S| - 1)!}{n!} \cdot \big[ v(S \cup \{i\}) - v(S) \big].$$

Shapley always **exists, is unique, and satisfies** four fairness axioms: Efficiency, Symmetry, Dummy/Null, and Additivity. It captures *how much each agent deserves* rather than *whether they would defect*.

### Trade-off

- Stability $\ne$ fairness. The Shapley allocation may **not** be in the core (so it can be fair-but-unstable), and core allocations may be unfair (a player might be paid much more than their average contribution because they have outside-option leverage).
- A "good" coalition structure ideally has a Shapley value that **lies inside a non-empty core** — stable AND fair. This is not always achievable.

**Marking hints:**
- 2 marks for naming Core = stability and stating the 2 conditions.
- 2 marks for naming Shapley = fairness and giving the formula or "average marginal contribution".
- 1 mark for the trade-off / observation that they can disagree.

**Time target:** 5 min.

---

## Q3(e) [5 marks] — Using complexity to avoid manipulation

**Question (verbatim):**
> "Voting is widely used to make group decisions and voting is vulnerable to manipulation. It is known that we can use complexity to avoid vote manipulation. Briefly explain the idea."

**Model Answer:**

**Background.** The **Gibbard-Satterthwaite theorem** states that any reasonable voting rule with $\ge 3$ candidates is in principle **manipulable** — there always exists a profile where some voter can benefit by misreporting their preferences. We cannot rule out manipulation by *axiomatic design alone*.

**The complexity-based defence (Bartholdi-Tovey-Trick framework).** Even if manipulation is theoretically possible, it can be made **computationally infeasible** to find the manipulation. We choose voting rules where the "find an optimal lie" problem is **NP-hard**:

- **Single Transferable Vote (STV)**: deciding whether a coalition of voters can elect a designated candidate by misreporting is NP-hard.
- **Kemeny rule, Dodgson, Young, second-order Copeland**: also NP-hard to manipulate.

A strategic voter could, in principle, benefit by lying — but they cannot **compute** the optimal lie in polynomial time. So in practice, voters with bounded computation default to honest reporting (or random guessing, which is no better).

**Trade-offs / caveats.**
- This is a *worst-case* defence; some restricted preference profiles (e.g., single-peaked) may admit polynomial-time manipulation.
- Recent work shows that "average-case" manipulation may still be tractable for many NP-hard rules — so complexity is a barrier, not a wall.
- Other defences exist: anonymity / secret ballots, randomised rules (Random Dictator), restricting voter info.

**One-line summary:** "Use a voting rule for which finding the optimal misreport is NP-hard, turning theoretical manipulability into practical honesty."

**Marking hints:**
- 1 mark for citing Gibbard-Satterthwaite.
- 2 marks for stating the idea (NP-hard manipulation = computationally infeasible).
- 1 mark for naming a concrete rule (STV / Kemeny).
- 1 mark for the limitation / caveat.

**Time target:** 5 min.

---

# Question 4 (25 marks) — Game Theory on Two Payoff Matrices

## Setup

**Matrix 1 (Table Q4a, 2×2):**

|             | B: left  | B: right  |
|-------------|----------|-----------|
| **A: up**   | (2, −4)  | (−3, −2)  |
| **A: down** | (1, 1)   | (−2, −4)  |

**Matrix 2 (Table Q4b, 3×2):**

|              | B: left | B: right |
|--------------|---------|----------|
| **A: up**    | (4, 0)  | (0, 6)   |
| **A: middle**| (2, 1)  | (4, 1)   |
| **A: down**  | (1, 4)  | (3, 1)   |

In each cell, **first number = A's payoff** (row player), **second number = B's payoff** (column player).

---

## Q4(a) [5 marks] — Dominant strategies

**Question (verbatim):**
> "Identify the dominant strategies (if any) of each player in these two payoff matrices. Briefly explain your answer."

**Model Answer:**

A strategy $s_i$ **(weakly) dominates** $s'_i$ for player $i$ iff $u_i(s_i, s_{-i}) \ge u_i(s'_i, s_{-i})$ for *every* opponent profile $s_{-i}$, with strict inequality in at least one. **Strict dominance** requires strict in all.

### Matrix 1

**A (up vs. down):**
- At B = left: $u_A(\text{up}) = 2 > 1 = u_A(\text{down})$ → up better.
- At B = right: $u_A(\text{up}) = -3 < -2 = u_A(\text{down})$ → down better.
→ **Inconsistent → no DS for A.**

**B (left vs. right):**
- At A = up: $u_B(\text{left}) = -4 < -2 = u_B(\text{right})$ → right better.
- At A = down: $u_B(\text{left}) = 1 > -4 = u_B(\text{right})$ → left better.
→ **Inconsistent → no DS for B.**

→ **Matrix 1: neither player has a dominant strategy.**

### Matrix 2

**A (up vs. middle vs. down):** check if any row dominates the others at every column.

- At B = left: A's payoffs are 4 (up), 2 (middle), 1 (down) → up best.
- At B = right: 0 (up), 4 (middle), 3 (down) → middle best.
→ Up is best at left but worst at right → **no row dominates** → no DS for A.

(Quick check on weak dominance between "middle" and "down": at B = left, 2 > 1; at B = right, 4 > 3. So **middle weakly (in fact strictly) dominates down**, but neither dominates *up* across both columns. So A has no overall DS, but down can be **eliminated by iterated dominance**.)

**B (left vs. right):**
- At A = up: $u_B(\text{left}) = 0 < 6 = u_B(\text{right})$ → right better.
- At A = middle: $u_B(\text{left}) = 1 = 1 = u_B(\text{right})$ → tie (weak).
- At A = down: $u_B(\text{left}) = 4 > 1 = u_B(\text{right})$ → left better.
→ **Inconsistent → no DS for B.**

→ **Matrix 2: A's "down" is dominated by "middle" (so it can be eliminated by iterated strict dominance), but no row dominates ALL others; B has no DS.**

**Marking hints:**
- 1 mark for the formal definition.
- 2 marks for Matrix 1 (cite both inconsistencies).
- 2 marks for Matrix 2 (note the partial dominance "middle ≻ down" if you have time).
- Common mistake: claiming "up" is dominant for A in Matrix 2 because it's best at B=left, ignoring B=right.

**Time target:** 4 min.

---

## Q4(b) [8 marks] — Nash equilibria

**Question (verbatim):**
> "Identify which strategy pairs (if any) in these two payoff matrices are in Nash equilibrium. Briefly explain your answer."

**Model Answer:**

A cell $(s_A, s_B)$ is a (pure-strategy) **Nash equilibrium** iff **neither player can unilaterally deviate to a strictly higher payoff**.

### Matrix 1

| Cell | Payoff | A's check | B's check | NE? |
|------|--------|-----------|-----------|-----|
| (up, left) | (2, −4) | A: 2 > 1, stay ✓ | B: −4 < −2 → deviate to right ✗ | ❌ |
| (up, right) | (−3, −2) | A: −3 < −2 → deviate to down ✗ | — | ❌ |
| (down, left) | (1, 1) | A: 1 > −2, stay ✓ | B: 1 > −4, stay ✓ | **✅ NE** |
| (down, right) | (−2, −4) | A: −2 > −3, stay ✓ | B: −4 < 1 → deviate to left ✗ | ❌ |

→ **Matrix 1: unique NE = (down, left) = (1, 1).**

### Matrix 2

Check all 6 cells:

| Cell | Payoff | A's check (compare A's payoff to other rows in same col) | B's check | NE? |
|------|--------|-----------------------|-----------|-----|
| (up, left) | (4, 0) | col-left: 4 (up), 2 (mid), 1 (down) → max=4, stay ✓ | row-up: 0 vs 6 → deviate to right ✗ | ❌ |
| (up, right) | (0, 6) | col-right: 0 (up), 4 (mid), 3 (down) → max=4 (mid) → deviate ✗ | — | ❌ |
| (middle, left) | (2, 1) | col-left max=4 (up) → deviate ✗ | — | ❌ |
| (middle, right) | (4, 1) | col-right max=4 (middle) → stay ✓ | row-mid: 1 vs 1 → tie, weakly stay ✓ | **✅ NE** |
| (down, left) | (1, 4) | col-left max=4 (up) → deviate ✗ | — | ❌ |
| (down, right) | (3, 1) | col-right max=4 (mid) → deviate ✗ | — | ❌ |

**Subtle point on (middle, right):** B is indifferent between left and right when A plays middle (both give B = 1). So B has no *strict* incentive to deviate, satisfying the (weak) NE definition. This is a **weak** Nash equilibrium.

→ **Matrix 2: NE = (middle, right) = (4, 1).** (A weak NE; if the marker insists on strict best response for B, this cell is "tied"; some answer keys also list (middle, left) as a weak NE for symmetry — if asked, list both and label them weak.)

**Marking hints:**
- 8 marks: ~4 per matrix.
- For each NE, show **both** players' deviation checks.
- Common mistake: not checking *every* cell in the 3×2.
- If you list (mid, right) as the only NE, justify the weak-equilibrium argument explicitly.

**Time target:** 8 min.

---

## Q4(c) [7 marks] — Pareto optimal outcomes

**Question (verbatim):**
> "Identify which outcomes in these two payoff matrices are Pareto optimal. Briefly explain your answer."

**Model Answer:**

Outcome $c$ is **Pareto optimal (PO)** iff no other outcome $c'$ has $u_A(c') \ge u_A(c)$ AND $u_B(c') \ge u_B(c)$ with at least one inequality **strict**. Pair-compare every cell against every other.

### Matrix 1

| Cell | Payoff | Dominated by another? | PO? |
|------|--------|-----------------------|-----|
| (up, left) | (2, −4) | (down, left)=(1,1): A 1<2, no domination. (others worse on at least one). **Not dominated.** | **✅ PO** |
| (up, right) | (−3, −2) | (down, left)=(1,1): A 1>−3 AND B 1>−2 → strictly dominates. | ❌ |
| (down, left) | (1, 1) | No other cell has both A ≥ 1 AND B ≥ 1. **Not dominated.** | **✅ PO** |
| (down, right) | (−2, −4) | (down, left)=(1,1) dominates: 1>−2 AND 1>−4. | ❌ |

→ **Matrix 1: PO = {(up, left)=(2, −4), (down, left)=(1, 1)}.**

### Matrix 2

| Cell | Payoff | Pareto check | PO? |
|------|--------|--------------|-----|
| (up, left) | (4, 0) | Compare with (mid, right)=(4,1): A tied (4=4) AND B 1>0 → **strictly dominates** → NOT PO. | ❌ |
| (up, right) | (0, 6) | No cell has A≥0 AND B≥6 simultaneously. **Not dominated.** | **✅ PO** |
| (middle, left) | (2, 1) | (mid, right)=(4,1): A 4>2 AND B tied → **strictly dominates** → NOT PO. | ❌ |
| (middle, right) | (4, 1) | Compare with (up, left)=(4,0): A tied, B 1>0 → not dominated by it. (down, left)=(1,4): A 1<4, no. (up, right)=(0,6): A 0<4, no. **Not dominated.** | **✅ PO** |
| (down, left) | (1, 4) | (up, right)=(0,6): A 0<1, no. (mid, right)=(4,1): A 4>1 but B 1<4, no. **Not dominated.** | **✅ PO** |
| (down, right) | (3, 1) | (mid, right)=(4,1): A 4>3 AND B tied → **strictly dominates** → NOT PO. | ❌ |

→ **Matrix 2: PO = {(up, right)=(0, 6), (middle, right)=(4, 1), (down, left)=(1, 4)}.**

**Marking hints:**
- 7 marks: ~3 for Matrix 1 (2 PO outcomes), ~4 for Matrix 2 (3 PO outcomes).
- Show at least one pair-comparison for every "Not PO" claim.
- Common mistake: missing (up, left)=(2,−4) in Matrix 1 — students often think a cell with negative B-payoff can't be PO, but it is (no other cell improves both players).

**Time target:** 7 min.

---

## Q4(d) [5 marks] — Social-welfare maximisers

**Question (verbatim):**
> "Identify which outcomes in these two payoff matrices maximize social welfare. Briefly explain your answer."

**Model Answer:**

**Social welfare** of outcome $c$ = $u_A(c) + u_B(c)$. The maximiser is the cell with the largest sum.

### Matrix 1

| Cell | Sum |
|------|-----|
| (up, left) | $2 + (-4) = -2$ |
| (up, right) | $-3 + (-2) = -5$ |
| (down, left) | $1 + 1 = \mathbf{2}$ |
| (down, right) | $-2 + (-4) = -6$ |

→ **Matrix 1 SW max = (down, left) = (1, 1), sum = 2.**

(Notice this is also the unique NE — Matrix 1 has a "happy alignment" where the NE coincides with the social-welfare-maximising and Pareto-optimal outcome.)

### Matrix 2

| Cell | Sum |
|------|-----|
| (up, left) | $4 + 0 = 4$ |
| (up, right) | $0 + 6 = \mathbf{6}$ |
| (middle, left) | $2 + 1 = 3$ |
| (middle, right) | $4 + 1 = 5$ |
| (down, left) | $1 + 4 = \mathbf{5}$ |
| (down, right) | $3 + 1 = 4$ |

→ **Matrix 2 SW max = (up, right) = (0, 6), sum = 6.**

(Note: SW-max = (up, right) is *not* the NE — Matrix 2 illustrates the classic conflict between equilibrium play and welfare maximisation.)

**Marking hints:**
- 5 marks: 1 mark for stating the formula, 2 marks for each matrix's correct sums + maximiser.
- Common mistake: confusing SW with Pareto optimality (they can differ).

**Time target:** 4 min.

---

# End-of-paper checklist (last 5 minutes)

- [ ] Q1(d): all 5 of $Ag_2$'s runs listed (don't drop the $e_3 \to e_2 \to e_4/e_5$ ones).
- [ ] Q2(b): policy went from $(a, a)$ → $(a, b)$ → $(a, b)$; final $V^*(S)=6$, $V^*(S')=5$.
- [ ] Q4: each NE check shows BOTH players' deviation checks.
- [ ] Q4: each "Not PO" cell has at least one pair-comparison shown.
- [ ] Matriculation number on every page.
