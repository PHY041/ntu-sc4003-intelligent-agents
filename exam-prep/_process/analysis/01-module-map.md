# SC4003 — First-Half Module Map (Zhang Jie, Modules 1-4)

**Source:** `text/module01.txt` … `module04.txt` (verbatim slide extracts).
**Purpose:** dense, definition-grade outline of what's actually in Zhang Jie's slides — fills gaps that `05-cheat-sheet.md` has only outlined.
**Convention:** quoted strings = verbatim slide wording. "[NOT IN SLIDES]" = standard textbook material that complements the slides but is not literally on Zhang Jie's deck — useful for essay padding but don't quote it as definitional.

---

## Module 1 — Why Agents? (motivational, lightly testable)

### Definitions to memorize (verbatim)

- **Agent (def 1):** "a computer system that is capable of independent action on behalf of its user or owner (figuring out what needs to be done to satisfy design objectives, rather than constantly being told)."
- **Agent (def 2):** "a computer system that is situated in some environment, and that is capable of autonomous action in the environment in order to meet its delegated objectives."
- **Multi-agent system:** "consists of a number of agents, which interact with one-another." Agents "act on behalf of users with different goals and motivations" and require "the ability to cooperate, coordinate, and negotiate."
- **Two course problems:** "agent design" (single-agent, micro) and "society design" (multi-agent, macro).

### The 5 trends (likely 1-mark "list" question)

1. **Ubiquity** (pervasiveness — processing power everywhere)
2. **Interconnection** (networked, distributed)
3. **Intelligence** ("complexity of tasks we can automate has grown steadily")
4. **Delegation** (control given to computers, even safety-critical, e.g. fly-by-wire)
5. **Human-orientation** (programming abstractions get higher and more human-like)

Programming progression cited: machine code → assembly → ML → subroutines → procedures/functions → ADTs → objects → **agents**.

### Objections to MAS (and Zhang Jie's standard rebuttals — exam-ready)

- "Just distributed/concurrent systems?" → agents are **autonomous** (decide independently) and can be **self-interested** (encounters are "economic").
- "Just AI?" → "We don't need to solve all of AI" + classical AI ignored social aspects.
- "Just economics/game theory?" → game theory is descriptive, not computational; doesn't handle bounded resources.
- "Just social science?" → cross-fertilization, not subsumption — artificial societies need not mirror human ones.

### Applications named in slides (memorize ≥2 each)

- **Single agents:** spacecraft control (NASA Deep Space 1), personal software assistants, interface/internet/e-commerce agents (Bargain Finder 1995, Jango 1997, Froogle 2003).
- **Multi-agent:** Air Traffic Control, workflow / business process (ADEPT — Jennings 1996, BT departments modeled as negotiating agents).

### Likely exam phrasings

- "List and briefly explain the 5 trends that motivated the emergence of multi-agent systems."
- "Distinguish multi-agent systems from (a) distributed systems, (b) classical AI, (c) game theory."
- "Give 2 applications each for individual agents and multi-agent systems."

---

## Module 2 — Intelligent Agents (heavily testable; environment + abstract architecture)

### Core definition (verbatim)

- "an agent is a computer system capable of autonomous action in some environment in order to meet its design objectives."
- **Intelligent agent** = "computer system capable of **flexible** autonomous action," where flexible = **reactive + pro-active + social** (the 3 named flexibility properties).

### Flexibility — 3 named properties

- **Reactive:** "maintains an ongoing interaction with its environment, and responds to changes that occur in it (in time for the response to be useful)." Compiler ≠ reactive (fixed env). Trivial reactive: thermostat.
- **Proactive:** "generating and attempting to achieve goals; not driven solely by events; taking the initiative." Recognises opportunities.
- **Social:** "ability to interact with other agents (and possibly humans) via some kind of agent-communication language, and perhaps cooperate."
- "Designing an agent that can balance the two [reactive vs proactive] remains an open research problem." — quotable for any "discuss" question.

### Other properties (slide list, briefly)

mobility, veracity, benevolence, rationality, learning/adaption.

### Agents vs neighbours (often a 4-mark compare question)

- **vs Objects (OOP):** agents (1) are autonomous — "decide for themselves whether to perform an action on request," (2) are smart — flexible behaviour, OOP says nothing about it, (3) are active — MAS is inherently multi-threaded ("each agent has at least one thread of active control"). Slogan: "Objects do it for free; agents do it because they want to; agents do it for money."
- **vs AI:** AI tries to solve everything (NLU, vision, common sense). Agents: choose right action in a limited domain. Etzioni: "We made our agents dumber and dumber and dumber until finally they made money."
- **vs Expert Systems (e.g. MYCIN):** ES "disembodied expertise," not situated, doesn't act on world. Some real-time process-control ES are agents.
- **vs Intentional Systems (Dennett):** intentional stance attributes belief/desire/intent. Three Dennett stances (likely a list Q): **Physical** (mass, energy) → **Design** (purpose, function) → **Intentional** (belief, intent). 1st-order intentional: beliefs/desires. 2nd-order: beliefs about beliefs.

### Environment properties — the 5 axes (CRITICAL — almost always asked)

| Axis | Easier end | Harder end |
|------|-----------|-----------|
| Accessibility | **Accessible** — agent gets complete, accurate, up-to-date info | Inaccessible (real world, internet) |
| Determinism | **Deterministic** — action has single guaranteed effect | Non-deterministic (real world) |
| Episodicity | **Episodic** — performance per-episode, no cross-episode reasoning | Non-episodic |
| Dynamism | **Static** — only changes via agent's actions | Dynamic — other processes interfere |
| Discreteness | **Discrete** — finite actions/percepts (chess) | Continuous (taxi driving) |

(Russell & Norvig examples: chess = discrete; taxi = continuous.)

### Abstract architecture formalism (exam-likely; cheat-sheet had outline only)

- Environment states: finite set **E**. Initial state **e₀ ∈ E**. Actions **Ac**.
- **Run:** interleaved sequence `r = (e₀, α₀, e₁, α₁, e₂, …)`.
- **R** = all finite runs over E and Ac. **R^Ac** = runs ending in an action. **R^E** = runs ending in an environment state.
- **State transformer function:** `τ : R^Ac → 2^E` (maps action-terminated run to a set of possible next states; non-deterministic).
- Note: environments are **history-dependent** and **non-deterministic**. If `τ(r) = ∅` the run has ended.
- **Environment** = triple `Env = ⟨E, e₀, τ⟩`.
- **Agent:** function `Ag : R^E → Ac` (maps history-of-states to action).
- **System** = pair (Ag, Env). Set of runs of Ag in Env: `R(Ag, Env)`.

### Pure-reactive vs state-based agents

- **Purely reactive:** `action : E → Ac` — no history, decision based only on current state. Thermostat.
- **With perception:** `see : E → Per`, `action : Per* → Ac`. Per = percepts.
- **With state (internal data structure I):** `see : E → Per`, `action : I → Ac`, `next : I × Per → I`.
- **Control loop (memorize the 5 steps, verbatim from slide 46):**
  1. start in initial state i₀
  2. observe env state e, generate percept see(e)
  3. update internal state via next(i₀, see(e))
  4. select action via action(next(i₀, see(e)))
  5. goto 2

### Tasks, utilities, optimal agents (the math half — cheat-sheet has formulas, here's the framework)

- **Utility over states:** `u : E → ℝ`. Problem: "difficult to specify a long-term view when assigning utilities to individual states." Aggregation choices: min / max / sum / average / discounted.
- **Utility over runs:** `u : R → ℝ`. "Inherently long-term view." Difficulties: "where do the numbers come from? we don't think in terms of utilities! hard to formulate tasks in these terms."
- **Tileworld** (named example — likely list Q): 2D grid with agent, tiles, obstacles, holes; agent pushes tiles into holes; "TILEWORLD changes with the random appearance and disappearance of holes." Used to study reactive-vs-deliberative balance, **bold vs cautious commitment** (cheat-sheet [15]).
- **Expected Utility:** `EU(Ag, Env) = Σ_r P(r | Ag, Env) · u(r)`.
- **Optimal agent:** `Ag_opt = argmax_{Ag ∈ AG} EU(Ag, Env)`.
- **Bounded optimal agent:** restrict to `AG_m` = agents implementable on machine m: `Ag_opt = argmax_{Ag ∈ AG_m} EU(Ag, Env)`.
- **Predicate task spec:** `Ψ : R → {0, 1}`. **Task environment** = `⟨Env, Ψ⟩`. Agent succeeds if every run of Ag in Env satisfies Ψ.
- **Achievement task:** goal set G ⊆ E; succeed if you reach any g ∈ G.
- **Maintenance task:** bad set B ⊆ E; succeed if you avoid all b ∈ B.
- **Agent synthesis** (automatic programming): algorithm `syn` is **sound** if every agent it returns succeeds; **complete** if it returns an agent whenever one exists.

### Likely exam phrasings (Module 2 is the densest definitional module)

- "List and explain the 5 environment properties. Classify (chess / taxi-driving / poker / a thermostat) along each axis."
- "Define a purely reactive agent. Why is a thermostat one? Contrast with a state-based agent."
- "Write down the formal definition of an environment, a run, and the state transformer function τ."
- "Define expected utility of an agent and bounded-optimal agent. Why is bounded optimality the practical notion?"
- "Distinguish achievement tasks and maintenance tasks. Give one example of each."

---

## Module 3 — Agent Decision Making (HEAVY computation; backs cheat sheet [9-11])

### Simple decisions — utility theory

- **Maximum Expected Utility principle:** choose action A that maximises `EU(A | E) = Σ_i P(Result_i(A) | E, Do(A)) · U(Result_i(A))`.
- **Lottery notation:** `L = [p, A; 1-p, B]`.
- **Preference relations:** `A ≻ B` strict, `A ~ B` indifferent, `A ⪰ B` weak.

### 6 rationality axioms (exam-likely list Q — all 6 verbatim)

1. **Orderability:** `(A ≻ B) ∨ (B ≻ A) ∨ (A ~ B)`.
2. **Transitivity:** `(A ≻ B) ∧ (B ≻ C) ⇒ (A ≻ C)`.
3. **Continuity:** `A ≻ B ≻ C ⇒ ∃p [p, A; 1-p, C] ~ B`.
4. **Substitutability:** `A ~ B ⇒ [p, A; 1-p, C] ~ [p, B; 1-p, C]`.
5. **Monotonicity:** `A ≻ B ⇒ (p ≥ q ⇔ [p, A; 1-p, B] ⪰ [q, A; 1-q, B])`.
6. **Decomposability:** `[p, A; 1-p, [q, B; 1-q, C]] ~ [p, A; (1-p)q, B; (1-p)(1-q), C]`.

If preferences obey these → behaviour describable as MEU. **Utility Principle:** `U(A) > U(B) ⇔ A ≻ B`. **MEU:** `U([p₁, S₁; …; pₙ, Sₙ]) = Σ_i p_i U(S_i)`.

### Utility scales

- **Positive linear transform:** `U'(x) = k₁ U(x) + k₂` with `k₁ > 0` (utilities unique up to this).
- **Normalised:** best = 1.0, worst = 0.0.
- **Micromort:** one-millionth chance of death.
- **QALY:** quality-adjusted life years.
- (Cheat sheet [8] adds **exponential utility** `U(x) = -e^(-x/R)` — that's tutorial-borne, not Module 3 slide-borne, but exam-relevant.)

### Multi-Attribute Utility Theory (MAUT)

- Attributes `X₁, X₂, …`; outcome vector `x = ⟨x₁, …, xₙ⟩`.
- **Strict dominance:** S₁ better than S₂ on every attribute.
- **Stochastic dominance:** distribution of S₁ first-order dominates S₂'s.
- **Preferential Independence (PI):** {X₁, X₂} PI of X₃ iff preference between `⟨x₁, x₂, x₃⟩` and `⟨x'₁, x'₂, x₃⟩` does not depend on x₃.
- **Mutual Preferential Independence (MPI):** every pair PI of its complement → additive value `V(S) = Σᵢ Vᵢ(Xᵢ(S))`.
- **Utility Independence (UI):** preferences over lotteries on X don't depend on values of Y.
- **Mutual Utility Independence (MUI)** with 3 attributes → multiplicative form: `U = k₁U₁ + k₂U₂ + k₃U₃ + k₁k₂U₁U₂ + k₂k₃U₂U₃ + k₃k₁U₃U₁`.

### Decision Networks (Belief net + decision + utility nodes)

- 3 node types: **chance** (oval), **decision** (rectangle), **utility** (diamond).
- Evaluation procedure (verbatim):
  1. Set evidence variables for current state.
  2. For each value of decision node:
     - set decision node to that value
     - calculate posterior probability of utility node's parents via BN inference
     - calculate resulting expected utility
  3. Return action with highest utility.
- **Umbrella network** is the canonical worked example (slides have full numerical walkthrough — go drill it).

### Value of Information (VOI) — formula in cheat sheet [10]

- `EU(α | E) = max_A Σᵢ U(Result_i(A)) · P(Result_i(A) | E, Do(A))`.
- After observing E': `EU(α' | E, E') = max_A Σᵢ U(Result_i(A)) · P(Result_i(A) | E, E', Do(A))`.
- **VOI:** `VOI(E') = Σ_k P(e_k | E) · EU(α_{e_k} | e_k, E) - EU(α | E)`.
- Take the test only if `VOI(E') > cost(E')`.

### Sequential decisions = MDPs

- **MDP components (memorize):**
  - States s, initial state s₀
  - Actions a, with A(s) the actions available at s
  - **Transition model** `P(s' | s, a)` — Markov: depends only on s and a, not history
  - **Reward function** R(s)
  - **Policy π(s):** mapping states → actions; the "solution" to an MDP
- **Discounted utility of state sequence:** `U([s₀, s₁, …]) = Σ_{t=0}^∞ γ^t R(s_t) ≤ R_max / (1 - γ)`, with `0 < γ < 1`. Discounting "makes sure total utility stays bounded" + "helps algorithms converge."
- **Bellman equation (canonical form):** `U(s) = R(s) + γ · max_{a ∈ A(s)} Σ_{s'} P(s' | s, a) · U(s')`.
- **Optimal action:** `π*(s) = argmax_{a ∈ A(s)} Σ_{s'} P(s' | s, a) · U(s')`.

### Two solution methods

- **Value Iteration:** start `U(s) = 0` ∀s; iterate `U_{i+1}(s) ← R(s) + γ · max_a Σ_{s'} P(s' | s, a) · U_i(s')` until convergence. Guaranteed to converge in the limit.
- **Policy Iteration:** alternate
  1. **Policy evaluation:** for fixed π, solve `U^π(s) = R(s) + γ Σ_{s'} P(s' | s, π(s)) · U^π(s')` (linear system, OR iterate `U_{i+1}(s) ← R(s) + γ Σ_{s'} P(s' | s, πᵢ(s)) · Uᵢ(s')`).
  2. **Policy improvement:** `π_{i+1}(s) = argmax_a Σ_{s'} P(s' | s, a) · U^πᵢ(s')`.
- Stop when policy unchanged.

### Worked examples in slides (drill these)

- **Game show** (Q1→Q4, increasing reward, prob of correct answer 9/10, 3/4, 1/2, 1/10) — backward induction: U_Q4 = $11,100; U_Q3 = $5,550; U_Q2 = $4,162; U_Q1 = $3,746.
- **Grid world** (Russell-Norvig 4×3): transition (0.1 / 0.8 / 0.1), R(s) = -0.04 non-terminal. Different optimal policies for different R(s).

### Likely exam phrasings

- "State and prove that maximisation of expected utility follows from the rationality axioms." (list axioms only is more likely)
- "Define preferential independence and mutual preferential independence. What form does the value function take under MPI?"
- "Given the umbrella network with values [as printed], compute EU(take) and EU(¬take) and the VOI of the forecast."
- "Define an MDP. Write the Bellman equation. Compare value iteration and policy iteration."

---

## Module 4 — Agent Architecture (essay-heavy; the "compare X and Y" module)

### Definitions to memorize

- **Agent architecture:** "a software design for an agent" — defines key data structures, operations on them, and control flow between operations. Contrast with the abstract `perception → state → decision → action` decomposition from M2.
- **Three eras (chronological):**
  1. 1956–1985: **symbolic reasoning** (deliberative)
  2. 1985–present: **reactive** movement (Brooks)
  3. 1990–present: **hybrid** architectures
- **Deliberative agent:** "(1) contains an explicitly represented, symbolic model of the world; (2) makes decisions via symbolic reasoning."

### Symbolic reasoning — 2 named problems (likely 2-mark sub-Q)

1. **Transduction problem** — "translating the real world into an accurate, adequate symbolic description, in time for that description to be useful" (vision, speech, learning).
2. **Representation/reasoning problem** — "how to symbolically represent information about complex real-world entities… and reason in time for the results to be useful" (KR, automated reasoning, planning).

Both unsolved; underlying issue = "complexity of symbol manipulation algorithms."

### Deductive reasoning agents — the framework (likely a "describe the algorithm" Q)

- **ρ** = theory (set of rules)
- **Δ** = logical database describing current world state
- **Ac** = action set
- **Δ ⊢_ρ φ** means φ is provable from Δ using ρ
- **Algorithm (verbatim):**
  ```
  for each a ∈ Ac do                       /* find an action explicitly prescribed */
      if Δ ⊢_ρ Do(a) then return a
  for each a ∈ Ac do                       /* find an action not excluded */
      if Δ ⊢_ρ ¬Do(a) then return a       /* Note: "not excluded" — slide says ¬Do(a) but logic per Wooldridge is "not provably forbidden" */
  return null
  ```
  (Slide as printed has `¬Do(a)`. Wooldridge's intended reading: "if Do(a) cannot be disproved.")
- **Vacuum World** worked example: predicates `In(x,y)`, `Dirt(x,y)`, `Facing(d)`; actions `{turn, forward, suck}` (turn = "turn right").

### 3 problems with deductive agents (slide-verbatim)

1. "How to convert video camera input to Dirt(0, 1)?" — the transduction problem in concrete form.
2. **Calculative rationality** — decision-making assumes a static environment (the world doesn't change while you reason).
3. **Decision-making using first-order logic is undecidable.**

**3 typical solutions:** weaken the logic; use symbolic non-logical representations; shift reasoning emphasis from run-time to design-time.

(Cheat sheet [13] also lists frame / ramification / qualification — these are classic AI-planning problems often cited together with deductive agents but **not on Zhang Jie's slide** explicitly. Use them as essay padding, not verbatim definitions.)

### AOP — AGENT0 and PLACA (Shoham)

- **AOP = Agent-Oriented Programming:** "a new programming paradigm, based on a societal view of computation"; programs agents in terms of belief / commitment / intention.
- **AGENT0** (LISP extension) — every agent has 4 components:
  1. set of **capabilities** (things the agent can do)
  2. set of initial **beliefs**
  3. set of initial **commitments** (things the agent will do)
  4. set of **commitment rules** ← key component
- **Commitment rule** has 3 parts: `(message condition, mental condition, action)`. On each cycle: match msg-condition against received messages; match mental-condition against beliefs; if rule fires, action goes into commitment set.
- **Action types:** private (internal computation) or communicative (send message).
- **Message types (3):** "requests" to commit; "unrequests" to refrain; "informs" to pass info.
- **PLACA** (Thomas, 1993 PhD): "Planning Communicating Agents" — fixes AGENT0's inability to plan / communicate via high-level goals. Uses **mental change rules**.

### Practical Reasoning (Bratman)

- **Practical reasoning** = reasoning directed toward actions ("weighing conflicting considerations for and against competing options"). Distinguished from **theoretical reasoning** (directed toward beliefs).
- 2 activities:
  1. **Deliberation** — deciding **what** state of affairs to achieve. Output: **intentions**.
  2. **Means-ends reasoning** — deciding **how** to achieve them. Output: **plan**.
- **Intentions vs desires** (Bratman quote): "once I intend to play basketball this afternoon, the matter is settled." Intentions are stronger; you don't keep re-weighing.

### Means-ends reasoning = planning

- Inputs: representation of (1) goal/intention, (2) state of environment, (3) available actions. Output: plan.
- **Blocks World** ontology: `On(x, y)`, `OnTable(x)`, `Clear(x)`, `Holding(x)`. **Closed-world assumption:** anything not stated is false.
- **STRIPS operators:** name + (arguments) + **pre-condition list** + **delete list** + **add list**. Slide example:
  ```
  Stack(x, y)
    pre  Clear(y) ∧ Holding(x)
    del  Clear(y) ∧ Holding(x)
    add  ArmEmpty ∧ On(x, y)
  ```
- **Plan** = sequence of actions with variables replaced by constants.

### BDI control loop — Agent Control Loop V1 (verbatim, slide 35)

```
1. while true
2.     observe the world;
3.     update internal world model;
4.     deliberate about what intention to achieve next;
5.     use means-ends reasoning to get a plan for the intention;
6.     execute the plan
7. end while
```

### Deliberation — 2 components

- **option generation:** function `options(beliefs, intentions) → desires` — generates set of alternatives.
- **filtering:** function `filter(beliefs, desires, intentions) → intentions` — chooses between alternatives, commits.

(Cheat-sheet's 4 BDI functions {brf, options, filter, plan} are the standard Wooldridge expansion of this loop — quote them in essays. **brf** = belief revision function: `brf(beliefs, percept) → beliefs`.)

### Reactive architectures — Brooks's Subsumption (CRITICAL named architecture)

- **Subsumption Architecture** (Brooks, 1986, MIT) =
  1. "A layering methodology for robot control systems"
  2. "A parallel and distributed method for connecting sensors and actuators"
- Each layer: connected, simple processors = **Augmented Finite State Machines (AFSMs)**.
- AFSM property: outputs are simple functions of inputs and local variables. **Inputs can be suppressed; outputs can be inhibited** → higher levels subsume lower; lower still function alone.
- "No internal model of the real world… use real world as the model." Quote: "The world really is a rather good model of itself."

### Brooks — 3 theses + 2 key ideas (memorize)

**Theses:**
1. Intelligent behaviour can be generated **without explicit representations** (of symbolic AI's kind).
2. Intelligent behaviour can be generated **without explicit abstract reasoning**.
3. Intelligence is an **emergent property** of certain complex systems.

**Key ideas:**
1. **Situatedness and embodiment** — real intelligence is in the world, not in disembodied theorem provers / expert systems.
2. **Intelligence and emergence** — intelligence arises from agent-environment interaction; "in the eye of the beholder."

### Subsumption worked examples (likely "list the rules" Q)

- **Allen** (Brooks's first): L0 = avoid + flee on approach. L1+0 = wandering. L2+1+0 = hallway following.
- **Steels' Mars Explorer** (5 rules — memorize order, lowest priority = highest layer):
  1. `if detect obstacle then change direction` (lowest level, highest priority)
  2. `if carrying samples and at base then drop samples`
  3. `if carrying samples and not at base then travel up gradient`
  4. `if detect a sample then pick sample up`
  5. `if true then move randomly` (default)

### Advantages / Limitations of reactive agents (likely 5+5 list Q — verbatim)

**Advantages (5):** Simplicity · Economy · Computational tractability · Robustness against failure · Elegance.

**Limitations (5):**
1. Need sufficient info from local environment (no env model).
2. Local-only decisions → "short-term view," can't use non-local info.
3. Hard to make reactive agents that **learn**.
4. Hard to **engineer specific agents** — emergent behaviour, no principled methodology.
5. Hard to engineer agents with **large numbers of behaviours** — interaction dynamics too complex.

### Hybrid architectures — TouringMachines & InteRRaP (the 2 named architectures)

- Motivation: neither pure deliberative nor pure reactive works. Build agent from ≥2 subsystems: a deliberative (symbolic, planner) + a reactive (no complex reasoning).
- **Often the reactive component has precedence over the deliberative one.**
- Leads to **layered architectures**, hierarchies of subsystems with higher layers handling more abstract info. "TOURINGMACHINES and INTERRAP are examples."
- **Key design problem:** what control framework to use for managing layer interactions.

### Layering styles (definitely a compare Q)

| | Horizontal layering | Vertical layering |
|---|---|---|
| Connections | Each layer directly connected to sensory input AND action output | Sensory input and action output each handled by at most one layer |
| Behaviour | Each layer "acts like an agent," producing action suggestions | Information flows up/down through the stack |
| With m actions/layer, n layers | **m^n interactions** to manage | **m²(n-1) interactions** |
| Bottleneck? | Yes — central control system bottleneck | No central bottleneck |
| Fault tolerance? | Better — layers independent | Worse — not fault-tolerant to single layer failure |

(Slide diagram explicitly gives m^n vs m²(n-1) — likely a "given m=3, n=4, compute interaction count" sub-Q.)

### Likely exam phrasings (Module 4 dominates first-half essay marks)

- "Describe the deductive reasoning agent. Give the algorithm. State 3 problems with this approach and 3 typical solutions."
- "Describe the AGENT0 commitment rule. What are the 3 message types?"
- "Distinguish deliberation from means-ends reasoning. What is the output of each?"
- "Describe Brooks's subsumption architecture. State Brooks's 3 theses. Give 5 advantages and 5 limitations of reactive agents."
- "Compare horizontal and vertical layering in hybrid architectures. Discuss bottleneck and fault tolerance trade-offs. Compute interaction count for given m, n."
- "Write out the BDI control loop. Define `brf`, `options`, `filter`, and `plan`."

---

## Cross-module synthesis — what Zhang Jie likely tests

Based on slide depth, redundancy across modules, and alignment with Wooldridge textbook chapter structure, the **5 highest-probability first-half exam questions**:

1. **5 environment properties + classify named environments** (Module 2). Zhang Jie's slides give one slide per axis — perfect for a 5-mark "list and explain + classify" question. Almost guaranteed to appear.

2. **MDP / Bellman equation + value iteration vs policy iteration** (Module 3). Tutorial 4 trains exactly this; slides have full math. Computation Q on a 3-state MDP is the single most-likely Zhang Jie question.

3. **Brooks's Subsumption Architecture — 3 theses + 5 advantages/limitations + worked rule example** (Module 4). The slide deck is heavy on Brooks and Steels' Mars rules — these named lists are the easiest exam fodder.

4. **Decision Network evaluation + VOI** (Module 3). The umbrella-network worked example is unusually detailed (multiple slides of CPT walkthrough) — high probability of a numerical reproduction-style question.

5. **BDI / Practical Reasoning essay** — describe the control loop, distinguish deliberation from means-ends reasoning, list option-generation and filtering functions (Module 4). Typically paired with one of: AGENT0 commitment-rule structure, OR horizontal-vs-vertical layering compare.

**Lower-probability but cheap-to-prep:** rationality axioms (M3 — list of 6, easy 6 marks), Dennett's 3 stances (M2), AGENT0 4 components + 3 message types (M4), Tileworld bold-vs-cautious (M2/M4 bridge).

---

## Report-back — gaps relative to existing master plan / cheat sheet

(See task report.)
