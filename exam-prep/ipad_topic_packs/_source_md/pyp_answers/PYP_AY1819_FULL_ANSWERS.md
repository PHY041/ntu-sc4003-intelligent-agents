---
title: "SC4003 — AY1819 Past Year Paper (with Model Answers)"
subtitle: "For practice — attempt before checking answers"
geometry: margin=0.7in
fontsize: 11pt
mainfont: "Helvetica"
header-includes:
  - \usepackage{fancyhdr}
  - \pagestyle{fancy}
  - \fancyhead[L]{SC4003 AY1819 — Full Answer Key}
  - \fancyhead[R]{\thepage}
---

# Instructions
- Cover the answer column when attempting.
- Time target: **2 hours total (~30 min/Q)**. Q1 ~25 min, Q2 ~30 min, Q3 ~30 min, Q4 ~25 min, plus 10 min review.
- Closed-book, calculator allowed.
- Marks total: **100 (4 Qs × 25 marks)**.

\newpage

# Question 1 (25 marks)

## Q1(a) [6 marks] — MAS objection rebuttal (distributed/concurrent systems)

**Question (verbatim):**

> The question 'Isn't a multi-agent system just a distributed/concurrent system?' is an objection to the multi-agent system field. Provide TWO arguments against this objection.

**Model Answer:**

Two arguments against this objection (3 marks each):

**1. Autonomy and self-interest of agents.** A multi-agent system (MAS) is built from agents that are *autonomous* and may be *self-interested* — each agent decides for itself whether to perform a requested action, and different agents may have *conflicting goals*. In contrast, a distributed/concurrent system is built from processes that share a common goal designed by a single architect; processes do not "decide" whether to cooperate, they are designed to cooperate.

**2. Negotiation, encounters, and incentive design.** MAS research is centrally concerned with how *self-interested* agents reach agreements: protocols such as Contract Net, auctions (Vickrey/VCG), coalition formation (Shapley/core), voting and mechanism design. Distributed-systems research is centrally concerned with resource sharing, synchronisation, fault tolerance and consistency among cooperating processes. The two fields ask fundamentally different research questions, even though they share some implementation primitives (message passing, asynchrony).

(Either of the following also gives full marks for the second argument: *game-theoretic strategic reasoning* — MAS uses game theory to analyse interactions; distributed systems do not — or *no central control* — MAS has no global designer/scheduler; distributed systems usually do.)

**Marking hints:**
- Examiner wants the words **"autonomous"**, **"self-interested"**, **"conflicting goals"**, and at least one of **"negotiation"** / **"mechanism design"** / **"no central control"**.
- Common mistake: saying "MAS uses agents, distributed uses processes" — that's a definition, not an *argument* against the objection.

**Time target:** 4 min.

---

## Q1(b) [6 marks] — "Social" property + 5 trends

**Question (verbatim):**

> One of the properties that an intelligent agent needs to have is "social". What does this property mean? Which of the five trends in the history of computing has made this property possible?

**Model Answer:**

**Definition of "social" (3 marks):** Being *social* means that an intelligent agent has the ability to interact with other agents (and possibly with humans) by means of an **agent-communication language**, in order to **cooperate, coordinate, and negotiate** with them — for example to share information, divide tasks, resolve conflicts, or jointly pursue goals.

**The five ongoing trends in the history of computing (memorize):**

1. **Ubiquity** — falling cost of processing makes computers pervasive.
2. **Interconnection** — computers are now ubiquitously networked rather than isolated.
3. **Intelligence** — the complexity of tasks we can automate is increasing.
4. **Delegation** — we give computers more control over more critical tasks.
5. **Human-orientation** — programming abstractions move closer to human concepts.

**The trend that made "social" possible (3 marks):** **Interconnection.** Once computers are ubiquitously networked, agents on different machines can find each other and exchange messages, which is a *prerequisite* for any social interaction. Without networked interconnection, there is no medium for cooperation, coordination or negotiation.

**Marking hints:**
- The single most important word the examiner wants is **"Interconnection"** for the second part.
- For the definition, hit at least 2 of {cooperate, coordinate, negotiate} and mention "communication language".

**Time target:** 4 min.

---

## Q1(c) [8 marks] — Agents vs Objects

**Question (verbatim):**

> Agents are different from objects. List FOUR main differences between agents and objects.

**Model Answer:**

The four main differences (2 marks each):

**1. Autonomy.** Agents *decide for themselves* whether to perform an action when asked. Objects perform any method invoked on them — they have no choice. (Slogan: *"Objects do it for free; agents do it because they want to."*)

**2. Flexible (intelligent) behaviour.** Agents are *reactive*, *proactive (goal-directed)* and *social* — three modes of behaviour balanced at runtime. Standard object orientation says nothing about how to build flexible behaviour; methods are simply called.

**3. Active vs passive (own thread of control).** Each agent is *active* — it has its own thread of control and runs its own perceive-deliberate-act loop continuously. A standard object is *passive* — it only does anything when one of its methods is invoked from outside.

**4. Self-interest is allowed.** Agents may be *self-interested*, with their own goals and utility functions that may conflict with those of other agents. Objects in a single program share a common purpose (the program's purpose) and do not have private goals. (Slogan: *"Agents do it for money."*)

**Marking hints:**
- Examiner wants the four named differences. The slogan from Wooldridge ("Objects do it for free; agents do it because they want to; agents do it for money") is a memorable mnemonic and earns goodwill.
- Common mistake: listing "agents have AI / objects don't" — too vague. Be specific about *autonomy*, *control flow*, *self-interest*.

**Time target:** 5 min.

---

## Q1(d) [5 marks] — Pure-reactive vs state-based agent

**Question (verbatim):**

> What is the main difference between a purely reactive agent and a state-based agent? Describe a scenario where a state-based agent is beneficial.

**Model Answer:**

**Main difference (3 marks):**

- A **purely reactive agent** chooses its action based *only on the current percept*. It has no memory of past percepts. Formally `action: E → Ac` (or `action: Per → Ac`).
- A **state-based agent** maintains an *internal state* `I` that summarises its history. Formally `see: E → Per`, `next: I × Per → I`, `action: I → Ac`. The internal state captures everything the agent has learned so far.

So a purely reactive agent is **stateless**; a state-based agent is **stateful** and can condition its behaviour on the *history* of percepts, not just the current one.

**Scenario where a state-based agent is beneficial (2 marks):**

Maze navigation. A robot must escape a maze whose layout it cannot see all at once. A purely reactive agent that decides "turn left at every junction" can loop forever or repeat dead-ends, because it has no way to remember which corridors it has already explored. A state-based agent stores a partial map of visited cells and avoids re-exploring them, allowing it to systematically search and exit the maze.

(Other valid examples: chess-playing agent — needs memory of moves; intrusion-detection agent — needs to recognise patterns over time; web-shopping bot — needs to remember the cart contents.)

**Marking hints:**
- Examiner wants both halves: (i) the function-signature contrast `E → Ac` vs `I → Ac` (or words "no memory" vs "internal state"), and (ii) a scenario where memory of past percepts is required.
- Common mistake: confusing "state-based" with "having goals" — the difference is *memory*, not goals.

**Time target:** 4 min.

\newpage

# Question 2 (25 marks) — Coffee-Robot Decision Network

**Setup (verbatim):**

> A robot can decide whether or not to go to get coffee for its owner. The robot is clumsy, and there is a probability of **0.4** that it will drop the coffee. The robot has sensors to know when it has dropped the coffee. It also has the option to clean up the floor. The utilities of different cases are given in Table Q2 below.

**Table Q2 (verbatim):**

| Whether to get coffee | Whether to drop coffee | Whether to clean up | Utility |
|:-:|:-:|:-:|:-:|
| No  | No  | No  | 0    |
| No  | No  | Yes | 20   |
| Yes | No  | No  | 100  |
| Yes | No  | Yes | -50  |
| Yes | Yes | No  | -100 |
| Yes | Yes | Yes | -50  |

---

## Q2(a) [10 marks] — 3 node types + draw decision network

**Question (verbatim):**

> What are the three types of nodes in a decision network for this problem? Draw the decision network.

**Model Answer:**

**Three node types (3 marks):**

1. **Chance node** (drawn as an *oval/ellipse*) — a random variable with a conditional probability table. Here: `Drop?` with `P(Drop = Yes | GetCoffee = Yes) = 0.4` and `P(Drop = Yes | GetCoffee = No) = 0`.
2. **Decision node** (drawn as a *rectangle*) — a variable the agent chooses. Here: `GetCoffee?` and `CleanUp?`.
3. **Utility node** (drawn as a *diamond*) — a deterministic function from its parents to a real-valued utility, given by Table Q2.

**Network (7 marks):**

```
        +-------------------+
        |    GetCoffee?     |  (Decision — rectangle)
        |     Y / N         |
        +---------+---------+
                  | (solid arrow — causal)
                  v
            (   Drop?    )       (Chance — oval)
            ( P=0.4 if Y )
                  |   \
   (dashed info arc)\   \(solid arrow)
                  v       \
        +-------------------+   \
        |     CleanUp?      |    \
        |      Y / N        |     \
        +---------+---------+      v
                  |              <  Utility  >  (Utility — diamond)
                  +-------------> ^
                                  |
            (also arrow GetCoffee --> Utility)
            (also arrow Drop      --> Utility)
            (also arrow CleanUp   --> Utility)
```

**Edge list (write all 5 arrows on your exam script):**

| From | To | Type |
|------|-----|------|
| `GetCoffee` | `Drop` | solid (causal) |
| `Drop` | `CleanUp` | **dashed** (information arc — drop is observed before clean-up decision) |
| `GetCoffee` | `Utility` | solid |
| `Drop` | `Utility` | solid |
| `CleanUp` | `Utility` | solid |

**Why the dashed arrow matters:** the robot's *sensors* tell it whether it dropped the coffee *before* it has to decide whether to clean up. This means `CleanUp` is a **conditional decision** (different action for each `Drop` outcome), which lets us take a *max over `CleanUp`* inside each `Drop` branch when computing expected utility.

**Marking hints:**
- Three node types: shape + name + 1-line role each (3 marks).
- Diagram: must show **all 5 arrows**, with the chance→decision arrow **dashed** to indicate the information arc.
- Common mistake: drawing only `GetCoffee → Utility` and forgetting the arrows from `Drop` and `CleanUp` to `Utility`.

**Time target:** 10 min.

---

## Q2(b) [6 marks] — Should robot clean up in each case?

**Question (verbatim):**

> If the robot gets coffee and drops it, should it clean up? If the robot gets coffee but does not drop it, should it clean up? If the robot does not get coffee, should it clean up?

**Model Answer:**

For each scenario, look up the two relevant utility entries from Table Q2 and pick the larger:

| Scenario | U(CleanUp = No) | U(CleanUp = Yes) | Decision |
|----------|-----------------|------------------|----------|
| Got coffee, dropped it       | -100 | **-50**  | **Clean up** (–50 > –100) |
| Got coffee, didn't drop      | **100**  | -50  | **Don't clean up** (100 > –50) |
| Didn't get coffee            | 0    | **20**   | **Clean up** (20 > 0) |

**Summary:**
- *If dropped*: **clean up** (saves 50 utils).
- *If didn't drop*: **don't clean up** (the floor is fine; cleaning costs 150 utils).
- *If didn't get coffee*: **clean up** (the robot has spare time to tidy; +20).

**Marking hints:**
- 2 marks per scenario, 6 marks total.
- Show the comparison numerically. Just writing "Yes/No" with no working risks losing marks.
- Common mistake: skipping the third scenario ("didn't get coffee") because it feels trivial. The 20-vs-0 comparison is worth 2 marks.

**Time target:** 4 min.

---

## Q2(c) [9 marks] — Should the robot get coffee?

**Question (verbatim):**

> Should the robot go to get coffee for its owner? Show clearly all the steps of calculation.

**Model Answer:**

We compute the expected utility of each top-level decision, using the *optimal* `CleanUp` decision inside each branch (from Q2(b)).

**Step 1 — `EU(GetCoffee = Yes)`:**

There are two `Drop` outcomes:

- `P(Drop = Yes | GetCoffee = Yes) = 0.4`. Given dropped, optimal CleanUp is *Yes* with U = **–50**.
- `P(Drop = No  | GetCoffee = Yes) = 0.6`. Given not dropped, optimal CleanUp is *No* with U = **100**.

```
EU(GetCoffee = Yes) = 0.4 · (-50) + 0.6 · (100)
                    = -20 + 60
                    = 40.
```

**Step 2 — `EU(GetCoffee = No)`:**

If the robot doesn't get coffee, no drop is possible (`P(Drop) = 0`). The only choice is CleanUp; from Q2(b), optimal CleanUp is *Yes* with U = **20**.

```
EU(GetCoffee = No) = 20.
```

**Step 3 — Compare and decide:**

```
EU(Yes) = 40   >   EU(No) = 20
```

**∴ The robot should get coffee** (expected utility 40 versus 20, an improvement of 20 utils).

**Marking hints:**
- 4 marks for the `EU(Yes)` calculation (must show both `Drop` branches and the *max over CleanUp* inside each).
- 3 marks for `EU(No)` (must show optimal CleanUp = Yes giving 20).
- 2 marks for the comparison + final decision.
- Common mistake: forgetting to take *max over CleanUp inside* each `Drop` branch — students sometimes average all 4 utilities (–100, –50, –50, 100) and get a wrong number.

**Time target:** 8 min.

\newpage

# Question 3 (25 marks)

## Q3(a) [6 marks] — MAS application: StarCraft agents

**Question (verbatim):**

> The popular online strategy game StarCraft has emerged as an important benchmark for AI. StarCraft is a complicated strategy game that requires players to consider hundreds of options at any given moment, to make strategic choices with payoffs a long way down the road, and to operate in a fast-changing environment with imperfect information. Each player starts with a number of worker units, which gather basic resources to build more units and structures and create new technologies. List and briefly explain a few key ideas in multi-agent systems which can be used to build a successful agent to play StarCraft.

**Model Answer:**

A successful StarCraft agent is itself a *multi-agent system* (workers, soldiers, scouts, base manager). Four key MAS ideas from the course apply directly:

**1. Reactive vs deliberative architecture (hybrid).** StarCraft requires *real-time micro* (dodge attacks, focus fire) handled by a *reactive layer*, and *long-horizon strategy* (build order, tech tree) handled by a *deliberative layer*. A successful agent combines both — the deliberative layer sets goals and the reactive layer executes them under hard real-time constraints.

**2. Cooperation and coordination via joint intentions / multi-agent planning.** Combat is won by *coordinated* unit groups, not individual unit play. The architect can use *joint intentions* (units commit to a shared plan, e.g. "flank from the right") and multi-agent planning to allocate roles within a squad and synchronise attacks.

**3. Communication with a shared ontology.** Sub-agents (scout, base, army-commander) share information about enemy positions and resource state through a common message format / blackboard. Without a shared ontology there is no way to fuse partial observations into a coherent picture.

**4. Imperfect-information reasoning + opponent modelling (POMDPs / belief states + learning).** StarCraft has *fog of war*, so the agent must maintain a *belief state* about enemy units it has not seen, and *model the opponent's strategy* (rush vs tech) from the few observations available. Reinforcement learning + opponent modelling has been used in DeepMind's AlphaStar.

(*Optional 5th if time:* **Negotiation via Contract Net** for task allocation among sub-agents — e.g. who builds the next pylon, who defends the choke point.)

**Marking hints:**
- 3-4 well-named bullets, ~1.5 marks each. Examiner rewards explicit *naming* of MAS concepts (joint intentions, POMDP, opponent modelling) more than a generic essay.
- Common mistake: writing about deep RL only — the question asks specifically for *multi-agent* ideas.

**Time target:** 6 min.

---

## Q3(b) [5 marks] — Leveled commitment Contract Net

**Question (verbatim):**

> In the classic Contract Net protocol, contracts have traditionally been binding. In the leveled commitment Contract Net protocol, the level of commitment is set by decommitting penalties. To be freed from the contract, an agent simply pays its penalty to the other contract party(ies). Explain the potential benefit of using such leveled commitment Contract Net protocol.

**Model Answer:**

**Standard binding Contract Net is suboptimal in *dynamic* environments**, because once a contract is signed, neither party can react to new information (a higher-value task arriving, the contractor failing, a price collapse). **Leveled commitment** lets either party break the contract by paying a pre-agreed penalty. The benefits are:

1. **Adaptivity to dynamic environments.** When a new, higher-value opportunity arrives, the contractor can decommit (pay penalty) and switch — something impossible under binding contracts. Likewise the manager can re-tender if conditions change.

2. **Strict improvement in expected social welfare.** Even after both parties pay decommitment penalties, the *total* welfare (manager + contractor) can be strictly higher than under enforced commitment. This is because the penalty is a *transfer between agents*, not a real loss; the gain from the new opportunity is real.

3. **Risk-sharing / exit option for both sides.** Both manager and contractor have a defined exit, which lowers the risk of contracting in the first place and so increases the *number* of useful contracts that get signed (better matching).

**Trade-off (mention for top marks):** higher transaction costs (penalty has to be negotiated and possibly enforced); risk of *strategic decommitment* if penalties are mis-set.

**Marking hints:**
- The phrase **"total welfare can improve even when both parties pay penalties"** is the key insight examiner is looking for.
- Common mistake: just saying "it's more flexible" without explaining *why* this raises expected utility.

**Time target:** 4 min.

---

## Q3(c) [5 marks] — Why first-price auction is not truthful

**Question (verbatim):**

> Explain why the first price auction is not truthful.

**Model Answer:**

**The first-price sealed-bid (FPSB) auction is not truthful: bidding your true value `v` is *not* a dominant strategy.**

**Reasoning:** In FPSB, the winner is the highest bidder *and pays their own bid*. If you bid `b = v` and win, your payoff is `v − b = 0`. If you instead *shade* your bid below `v` to some `b < v` and still win, your payoff is `v − b > 0`. So as long as you can win with a lower bid, you strictly prefer to *underbid*. Thus truth-telling is dominated by some shaded bid.

**Concrete counter-example.** Two bidders, true values `v₁ = 10`, `v₂ = 8`, and assume each plays truthfully. Then bidder 1 wins at price 10, payoff = 0. But bidder 1 could deviate to `b₁ = 9` and still win (since 9 > 8), paying only 9 and earning payoff = 1 > 0. So truthful bidding is *strictly dominated* for bidder 1.

**The optimal strategy** is to bid `b* = E[max of others' bids | I am highest] < v` (strictly below v). The optimal shade depends on the number of bidders and the distribution of others' values — the *more* competitors, the closer to v you must bid.

**∴ FPSB is not incentive-compatible: rational bidders shade below their true values.**

**Marking hints:**
- Show that *truthful* bidding gives 0 utility; show that *some* `b < v` gives strictly positive utility. That's the proof.
- Bonus marks for stating the optimal-shade formula (E of next-highest bid).
- Common mistake: writing "you might overpay" — that's not the right direction; the issue is you *can* underpay and still win.

**Time target:** 4 min.

---

## Q3(d) [5 marks] — Difference between core and Shapley value

**Question (verbatim):**

> Explain the difference between core and Shapley value.

**Model Answer:**

Both are solution concepts for *coalitional games* `⟨N, v⟩` (a set of players N and a characteristic function v that assigns a value to each coalition), but they answer **different questions**.

| Aspect | Core | Shapley value |
|--------|------|---------------|
| **Concept** | **Stability** — no group of players can profitably break away | **Fairness** — each player paid by their average marginal contribution |
| **Type of object** | A **set** of payoff vectors (possibly empty, possibly large) | A **single, unique** payoff vector |
| **Conditions** | (a) `Σᵢ xᵢ = v(N)` (efficient), and (b) for every coalition `S`, `Σᵢ∈S xᵢ ≥ v(S)` (no deviation profitable) | `φᵢ(v) = Σ_{S⊆N\{i}} [\|S\|! (n−\|S\|−1)! / n!] · [v(S∪{i}) − v(S)]` |
| **Existence** | May be **EMPTY** (no stable allocation exists) | Always **EXISTS and is UNIQUE** |
| **Axioms / motivation** | Derived from coalitional rationality | Characterised by 4 axioms: efficiency, symmetry, dummy, additivity |

**Key contrast in one sentence:** The **core** asks *"is the grand coalition stable?"* — its allocations are sets of payoffs that no sub-coalition wants to leave; the **Shapley value** asks *"what is each player worth?"* — it gives a single, unique fair allocation regardless of stability.

**They can disagree:** the Shapley value is not always in the core, and the core can be empty even when the Shapley value is well-defined.

**Marking hints:**
- Examiner wants the **stability vs fairness** dichotomy stated explicitly.
- Examiner also wants: core = **set, may be empty**; Shapley = **single vector, always exists**.
- Common mistake: treating them as equivalent fairness concepts.

**Time target:** 4 min.

---

## Q3(e) [4 marks] — Manipulation in voting

**Question (verbatim):**

> Explain manipulation in voting.

**Model Answer:**

**Definition.** *Manipulation* (also called *strategic voting* or *tactical voting*) occurs when a voter **misrepresents their true preferences** in order to obtain a social outcome they prefer to the one that would result from sincere voting. A voting protocol is *manipulable* if for some preference profile, some voter has an incentive to lie.

**Worked example (plurality manipulation).** Suppose 40% of voters truly rank `A > B > C`, 35% rank `C > B > A`, and 25% rank `B > C > A`. Under sincere plurality voting, A wins (40 > 35 > 25). The 25% B-supporters realise B cannot win and that their truthful vote is "wasted". By instead reporting `C` as their top choice, they swing the election to C (35 + 25 = 60), which they prefer to A. They have *manipulated* the outcome by lying about their preferences.

**Why it matters.** Manipulability undermines the legitimacy of a voting rule and makes outcomes depend on voters' beliefs about each other rather than on true preferences.

**Defenses (mention for top marks):**

- **Gibbard–Satterthwaite theorem:** every reasonable voting rule with ≥ 3 alternatives is manipulable in principle.
- **Complexity as a barrier (Bartholdi–Tovey–Trick):** rules such as STV and Kemeny are *NP-hard to manipulate*, so even though manipulation is theoretically possible, *finding* the manipulation is computationally infeasible.

**Marking hints:**
- 1 mark for clean definition; 2 marks for example or formal description; 1 mark for Gibbard–Satterthwaite or NP-hard defense.
- Common mistake: confusing *manipulation* with *mis-counting* or *fraud* — manipulation is a voter changing their **reported** ranking, not the protocol being broken.

**Time target:** 4 min.

\newpage

# Question 4 (25 marks) — Game Theory Matrices

**Setup (verbatim):**

> Consider the two payoff matrices 1 and 2 in Table Q4a and Table Q4b respectively. The first number in each entry is the payoff received by the row player A, while the second number is the payoff received by the column player B.

**Table Q4a — Payoff matrix 1:**

| | B: left | B: right |
|---|:---:|:---:|
| **A: up**   | (-1, 0) | (2, 1)  |
| **A: down** | (0, 2)  | (1, -1) |

**Table Q4b — Payoff matrix 2:**

| | B: left | B: right |
|---|:---:|:---:|
| **A: up**   | (2, -2) | (-1, -1) |
| **A: down** | (1, 1)  | (-1, 0)  |

---

## Q4(a) [5 marks] — Dominant strategies

**Question (verbatim):**

> Identify the dominant strategies (if any) of each player in these two payoff matrices. Briefly explain your answer.

**Model Answer:**

### Matrix 1

**Player A (rows):** Compare row *up* against row *down*, holding B's column fixed.
- At B = left:  payoff to A is `-1` (up) vs `0` (down). → *down* is better.
- At B = right: payoff to A is `2` (up)  vs `1` (down). → *up* is better.

The best row depends on B's column → **A has no dominant strategy** in Matrix 1.

**Player B (columns):** Compare column *left* against column *right*, holding A's row fixed.
- At A = up:   payoff to B is `0` (left) vs `1` (right). → *right* is better.
- At A = down: payoff to B is `2` (left) vs `-1` (right). → *left* is better.

The best column depends on A's row → **B has no dominant strategy** in Matrix 1.

### Matrix 2

**Player A (rows):**
- At B = left:  `2` (up) vs `1` (down). → *up* is better.
- At B = right: `-1` (up) vs `-1` (down). → tie.

For every column, *up* gives A at least as much as *down*, and strictly more at left. So **`up` weakly dominates `down`** → **A's dominant strategy is `up` (weakly dominant)**.

**Player B (columns):**
- At A = up:   `-2` (left) vs `-1` (right). → *right* is better.
- At A = down: `1` (left)  vs `0`  (right). → *left* is better.

Inconsistent → **B has no dominant strategy** in Matrix 2.

**Summary:** Matrix 1 — neither player has a DS. Matrix 2 — A has the (weakly) dominant strategy *up*; B has no DS.

**Marking hints:**
- Show the column-by-column / row-by-row comparison explicitly.
- Distinguish *weak* from *strict* dominance — Matrix 2's `up` is *weakly* dominant (tie at right column).
- Common mistake: missing the weak DS in Matrix 2 because students require strict dominance everywhere.

**Time target:** 5 min.

---

## Q4(b) [8 marks] — Nash equilibria

**Question (verbatim):**

> Identify which strategy pairs (if any) in these two payoff matrices are in Nash equilibrium. Briefly explain your answer.

**Model Answer:**

A pure-strategy Nash equilibrium is a cell where **neither player wants to unilaterally deviate**.

### Matrix 1 — check each of the 4 cells

| Cell | Payoff (A, B) | A's check (best row at this column?) | B's check (best column at this row?) | NE? |
|------|----------------|--------------------------------------|---------------------------------------|-----|
| (up, left)   | (-1, 0)  | A: at B=left, max is 0 (down). A wants to deviate. | — | No |
| (up, right)  | (2, 1)   | A: at B=right, max is 2 (up). Stays.        | B: at A=up, max is 1 (right). Stays.        | **Yes — NE** |
| (down, left) | (0, 2)   | A: at B=left, max is 0 (down). Stays.        | B: at A=down, max is 2 (left). Stays.        | **Yes — NE** |
| (down, right)| (1, -1)  | A: at B=right, max is 2 (up). A wants to deviate. | — | No |

**Matrix 1 has TWO pure-strategy Nash equilibria: `(up, right) = (2, 1)` and `(down, left) = (0, 2)`.**

### Matrix 2 — check each of the 4 cells

| Cell | Payoff (A, B) | A's check | B's check | NE? |
|------|----------------|-----------|-----------|-----|
| (up, left)   | (2, -2)  | A: max col-left = 2 (up). Stays. | B: max row-up = -1 (right). Wants to deviate. | No |
| (up, right)  | (-1, -1) | A: max col-right = -1 (tied up/down). Stays (weakly). | B: max row-up = -1 (right). Stays (weakly). | **Yes — NE** |
| (down, left) | (1, 1)   | A: max col-left = 2 (up). Wants to deviate. | — | No |
| (down, right)| (-1, 0)  | A: max col-right = -1 (tied up/down). Stays. | B: max row-down = 1 (left). Wants to deviate. | No |

**Matrix 2 has ONE pure-strategy Nash equilibrium: `(up, right) = (-1, -1)`** (weak NE — both players are tied with their alternatives but neither *strictly* prefers to deviate).

**Sanity-check via DS:** in Matrix 2, A has weakly-dominant `up`; given this, B's best response in row up is `right` (-1 > -2). So `(up, right)` falls out of iterated dominance. ✓

**Marking hints:**
- Examiner expects you to check **all 4 cells in each matrix** explicitly. Don't skip cells.
- For each candidate NE, state both players' best-response check.
- Common mistake: forgetting that two NEs can coexist (Matrix 1) — Battle-of-the-Sexes-style coordination game.

**Time target:** 8 min.

---

## Q4(c) [7 marks] — Pareto optimal outcomes

**Question (verbatim):**

> Identify which outcomes in these two payoff matrices are Pareto optimal. Briefly explain your answer.

**Model Answer:**

**Definition recap.** Outcome `x` is *Pareto optimal* (PO) iff no other outcome `y` exists where every player is at least as well off and at least one is strictly better. Equivalently: `x` is PO iff *no other cell weakly dominates it*.

### Matrix 1

Compare each cell against the others.

- **(up, left) = (-1, 0)**: vs (up, right) = (2, 1): A: 2 > -1, B: 1 > 0. (2,1) **strictly dominates** (-1,0). → **NOT PO.**
- **(up, right) = (2, 1)**: any cell with A ≥ 2 and B ≥ 1? No. → **Pareto optimal ✓**
- **(down, left) = (0, 2)**: any cell with A ≥ 0 and B ≥ 2? Check (2,1): B = 1 < 2 ✗. (-1,0): A = -1 < 0 ✗. (1,-1): B = -1 < 2 ✗. None. → **Pareto optimal ✓**
- **(down, right) = (1, -1)**: vs (up, right) = (2, 1): A: 2 > 1, B: 1 > -1. **Dominated**. → **NOT PO.**

**Matrix 1 Pareto-optimal outcomes: `(up, right) = (2, 1)` and `(down, left) = (0, 2)`.**

### Matrix 2

- **(up, left) = (2, -2)**: any cell with A ≥ 2 and B ≥ -2? Check all: (-1,-1): A < 2 ✗. (1,1): A < 2 ✗. (-1,0): A < 2 ✗. None. → **Pareto optimal ✓**
- **(up, right) = (-1, -1)**: vs (down, left) = (1, 1): A: 1 > -1, B: 1 > -1. **Dominated**. → **NOT PO.**
- **(down, left) = (1, 1)**: any cell with A ≥ 1 and B ≥ 1? (2,-2): B = -2 < 1 ✗. (-1,-1): A < 1 ✗. (-1,0): A < 1 ✗. None. → **Pareto optimal ✓**
- **(down, right) = (-1, 0)**: vs (down, left) = (1, 1): A: 1 > -1, B: 1 > 0. **Dominated**. → **NOT PO.**

**Matrix 2 Pareto-optimal outcomes: `(up, left) = (2, -2)` and `(down, left) = (1, 1)`.**

**Marking hints:**
- For each cell you call NOT-PO, name the dominating cell.
- For each cell you call PO, briefly state "no other cell weakly dominates".
- Common mistake: confusing Pareto optimality with Nash equilibrium — they are *unrelated concepts*. Note Matrix 2's `(up, right) = (-1, -1)` is the unique NE but is NOT PO (everyone prefers `(down, left) = (1, 1)`!) — this is the Prisoner's-Dilemma-style outcome.

**Time target:** 7 min.

---

## Q4(d) [5 marks] — Social welfare maximisers

**Question (verbatim):**

> Identify which outcomes in these two payoff matrices maximize social welfare. Briefly explain your answer.

**Model Answer:**

**Definition.** Social welfare of an outcome = sum of all players' payoffs. The social-welfare-maximising outcome is the cell with the largest sum.

### Matrix 1 — sums

| Cell | Sum |
|------|-----|
| (up, left)    = (-1, 0) | -1 + 0 = **-1** |
| (up, right)   = (2, 1)  | 2 + 1  = **3** ★ |
| (down, left)  = (0, 2)  | 0 + 2  = **2** |
| (down, right) = (1, -1) | 1 + (-1) = **0** |

**Maximum = 3 at `(up, right)`.** ∴ Matrix 1 social-welfare maximiser: **`(up, right) = (2, 1)`**.

### Matrix 2 — sums

| Cell | Sum |
|------|-----|
| (up, left)    = (2, -2)  | 2 + (-2) = **0** |
| (up, right)   = (-1, -1) | -1 + (-1) = **-2** |
| (down, left)  = (1, 1)   | 1 + 1     = **2** ★ |
| (down, right) = (-1, 0)  | -1 + 0    = **-1** |

**Maximum = 2 at `(down, left)`.** ∴ Matrix 2 social-welfare maximiser: **`(down, left) = (1, 1)`**.

**Cross-check link to Q4(b)–(c):**
- Matrix 1: SW maximiser `(up, right) = (2, 1)` is also a NE *and* PO. Nice and consistent.
- Matrix 2: SW maximiser `(down, left) = (1, 1)` is **PO but NOT a NE** (the unique NE is `(up, right) = (-1, -1)` with SW = -2). This is a classic Prisoner's-Dilemma signature — equilibrium play yields lower social welfare than the cooperative cell.

**Marking hints:**
- Show the sums table for each matrix.
- 1 sentence on the link to NE/PO at the end is a clean way to seal full marks.
- Common mistake: averaging instead of summing, or only listing the SW value without the cell name.

**Time target:** 4 min.

---

# END OF PAPER

**Total marks: 6 + 6 + 8 + 5 (Q1) + 10 + 6 + 9 (Q2) + 6 + 5 + 5 + 5 + 4 (Q3) + 5 + 8 + 7 + 5 (Q4) = 100 marks. ✓**

**Strategic notes for AY1819:**

- This paper is **arithmetically lighter** than later years (AY2122 had a 19-mark policy iteration). Q2 coffee-robot is a free 25 marks if you've drilled Pack 03.
- **Q3 is the hardest sub-bag**: 5 different topics in 25 marks (CN-leveled commitment, FPSB, Core/Shapley, Manipulation, plus the StarCraft essay). Allow 30 minutes.
- **Q4 has 2 matrices**, so budget 12-13 minutes per matrix.
- **Highest yield drill before tomorrow:** the coffee-robot template — appears verbatim in AY2324 with different numbers.
