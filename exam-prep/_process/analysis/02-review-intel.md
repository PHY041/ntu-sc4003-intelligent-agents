# SC4003 Intelligent Agents — Exam Intel from Review Decks

**Sources:**
- `MAS Review.pdf` — 12 slides, Prof Bo An, "SUMMARY OF THE 2nd HALF" (red-highlighted bullets = explicit emphasis)
- `202604 Agents.pdf` — 41 slides, Prof Bo An, "Agentic AI" guest lecture (Modules 9 / Part I AI Agent + Part II Agentic RL)

**Document character:**
- (a) **MAS Review.pdf is exam revision specifically.** Title literally is "Summary of the 2nd Half". Each slide is a module-level checklist of bullet points; topics highlighted in **red text** are the lecturer's explicit emphasis = "this is what I will test you on". Black bullets = secondary. This is the cleanest exam blueprint imaginable.
- (b) **No explicit exam format hints** ("4 of 6", "answer 3", time limits, etc.) appear in either deck. But Review covers exactly the second half (Modules 6, 7, 8.1, 8.2, 8.3, 8.4, 9) — implies exam covers same scope.
- (c) **CRITICAL exclusion (must not miss):** 202604 Agents.pdf slide 25 (Outline – Agentic RL) explicitly says **"Reinforcement Learning [Not covered in exam]"** in red. So MDP / PPO / GRPO / Bellman / value iteration / RL training loop are OUT for the second-half-of-course exam. (Note: this exclusion is for the agentic-RL guest content; classical agent RL/MDP from Module 3 may still apply for the first-half — confirm with your own first-half notes. The 202604 doc itself rules out the agentic-RL content.)
- (c) **Single highest-confidence prediction:** **Shapley value calculation question on a 3-player coalitional game** (worked numerical) PLUS **a Vickrey/auction-truthfulness short proof or numerical** PLUS **a voting-protocol question that exposes Plurality's tactical-voting flaw or runs Borda count**. These three are red-flagged in MAS Review and each has a clean numerical worked example pattern in the underlying module decks.

---

## 1. Top 5 Most-Likely Exam Topics (ranked by red-flag density across both PDFs)

| Rank | Topic | Module | Evidence |
|---|---|---|---|
| **1 — CRITICAL** | **Shapley value: how to calculate + properties** | 8.4 (Coalitions) | Both bullets red-flagged on slide 10 of MAS Review. "How to calculate" + "Properties of Shapley value" are the only two sub-bullets with red. The Core is also red. Coalition formation has a clean numerical pattern. |
| **2 — CRITICAL** | **Auction types comparison + Vickrey truthfulness** | 8.2 (Auctions) | Slide 8 MAS Review: "Standard auctions" header is red; all 4 types listed in red (English / Dutch / First-price sealed bid / **Vickrey auction and its truthfulness**). VCG (Vickrey/Clarke/Groves) listed under combinatorial. Auction questions are the classic SC4003 numerical staple. |
| **3 — CRITICAL** | **Voting: Plurality (tactical voting) + Borda count + Pareto / IIA** | 8.3 (Voting) | Slide 9 MAS Review: red bullets on "Plurality → Strategic manipulation: tactical voting", "Borda count", and "Desirable properties: Pareto property; Independence of Irrelevant Alternatives". Condorcet's paradox in black (still likely). |
| **4 — HIGH** | **Game-theoretic solution concepts** (Dominant strategy / Nash equilibrium / Pareto optimal / Social welfare) on a payoff matrix | 8.1 (Game Theory Foundation) | Slide 6–7 MAS Review: "Solution concepts (How agents will behave)" is red, all 4 sub-bullets red. Slide 7 reproduces the **exact** Prisoner's Dilemma payoff matrix to analyse (see §2). |
| **5 — HIGH** | **Contract Net 5-stage protocol** (Recognition → Announcement → Bidding → Awarding → Expediting) | 7 (Cooperative MAS) | Slide 4 MAS Review: ALL 5 stages listed in red. Single-most explicit memorization target. Likely a "name the stages and explain each" short-answer. |

**Tier-2 (likely but lower-evidence):**
- AI Agent: difference between LLM and AI Agent + components of AI Agent (Module 9 / 202604 Part I — both red on Review slide 11; full lecture devoted to it).
- Definition of multi-agent systems + interaction (cooperate / coordinate / negotiate) — Module 6 (red bullets on Review slide 2).
- Cooperative distributed problem solving 3 stages (Problem decomposition → Sub-problem solution → Answer synthesis) + Task sharing vs Result sharing (Blackboard / Subscribe-notify) — Module 7.
- Prisoner's Dilemma cooperation recovery: **Program equilibria, mediators, the shadow of the future** (Review slide 6 calls these out by name).

**Tier-3 (mentioned, low-priority):**
- Applications (Interface / Internet / E-commerce / Workflow / Distributed sensing / Marketplaces / VANETs) — black text on Review, breadth-only.
- Sequential majority election / Majority graphs — black on slide 9.
- Induced graph / Marginal contribution nets (coalition representations) — black on slide 10.
- Handling inconsistency (3 ways) and Coordination (social norms / joint intentions / mutual modelling / multi-agent planning) — black on slide 5.

**EXPLICITLY OUT OF SCOPE:**
- Reinforcement Learning content from the Agentic AI lecture (PPO clipped objective, GRPO group-relative advantage, GAE, MDP formal definition as taught in Part II, RL training loop, outcome vs process reward) — slide 25 of 202604 Agents.pdf says "[Not covered in exam]" in red. **Do not waste time on the PPO / GRPO formulas** (slides 34–37).

---

## 2. Worked Examples to Memorize (with verbatim numbers)

### 2.1 — Prisoner's Dilemma payoff matrix (MAS Review slide 7, exact)

|  | **j defect** | **j cooperate** |
|---|---|---|
| **i defect** | (-1, -1) | (4, 0) |
| **i cooperate** | (0, 4) | (2, 2) |

**Note these are NOT the textbook (3,3)/(0,5)/(5,0)/(1,1) numbers — Bo An uses his own (-1,-1)/(4,0)/(0,4)/(2,2).** Memorize THESE.

Required answers to drill on this matrix:
- **Dominant strategy for i:** Defect (against j defect: -1 > 0; against j cooperate: 4 > 2).
- **Dominant strategy for j:** Defect (symmetric).
- **Nash equilibrium:** (Defect, Defect) → payoff (-1, -1). Both have dominant strategy → unique NE.
- **Pareto optimal outcomes:** (Cooperate, Cooperate) = (2,2); (Defect, Cooperate) = (4,0); (Cooperate, Defect) = (0,4). The NE (-1,-1) is **NOT** Pareto optimal — Pareto-dominated by (2,2). This is the classic PD pathology and the most likely exam question.
- **Social welfare maximizer:** (Cooperate, Cooperate) → 2+2 = 4. (Defect/Cooperate) → 4+0 = 4. Both tie at maximum welfare 4. (Trick: there can be ties.)
- **How to recover cooperation:** Program equilibria + mediators + the shadow of the future (iterated game / Folk Theorem). Memorize these three names.

### 2.2 — Shapley value (Module 8.4) — pattern to drill

The Review explicitly flags "How to calculate" + "Properties". Expect a 3-player game where you compute φᵢ for each i.

**Formula to memorize verbatim:**
$$\varphi_i(v) = \sum_{S \subseteq N \setminus \{i\}} \frac{|S|! \, (n - |S| - 1)!}{n!} \, [\, v(S \cup \{i\}) - v(S)\,]$$

Equivalently (more practical for 3-player problems): average marginal contribution over all n! orderings.

**Properties to recite (4):**
1. **Efficiency** — Σᵢ φᵢ(v) = v(N).
2. **Symmetry** — if i and j are interchangeable in v, then φᵢ = φⱼ.
3. **Dummy / Null player** — if v(S∪{i}) = v(S) for all S, then φᵢ = 0.
4. **Additivity (Linearity)** — φᵢ(v + w) = φᵢ(v) + φᵢ(w).

**Drill: 3-player canonical setup.** With players {1, 2, 3} and n=3, there are 3! = 6 permutations. For each permutation σ, player i's marginal is v(predecessors ∪ {i}) − v(predecessors). Sum over 6 permutations and divide by 6.

Alternative weight formula numerics for n=3:
- |S|=0 → weight 0!·2!/3! = 2/6 = **1/3**
- |S|=1 → weight 1!·1!/3! = 1/6 = **1/6** (×2 such S, so 2/6 = 1/3 total)
- |S|=2 → weight 2!·0!/3! = 2/6 = **1/3**

Memorize these three weights — they let you compute φᵢ in seconds for any 3-player characteristic function.

**Also the Core (red on Review slide 10):** A payoff vector x = (x₁, …, xₙ) is in the **core** iff (a) Σxᵢ = v(N) (efficient) AND (b) for every coalition S, Σᵢ∈S xᵢ ≥ v(S) (no coalition can profitably defect). The core can be empty.

### 2.3 — Vickrey auction truthfulness (Module 8.2)

**Vickrey auction = sealed-bid second-price auction.** Highest bidder wins, pays second-highest bid.

**Truthfulness claim to memorize:** Bidding your true valuation is a (weakly) **dominant strategy** in a Vickrey auction.

**Standard exam-style proof sketch (case analysis on bid b vs true value v):**
- If b > v (overbid): you might win an auction at price > v → negative utility. Truthful bidding never does worse than this case; sometimes strictly better. Overbidding never strictly helps.
- If b < v (underbid): you might lose an auction you would have won at a price < v → forgo positive utility. Underbidding never strictly helps.
- ∴ b = v weakly dominates all other strategies.

**VCG / Vickrey-Clarke-Groves** (red bullet on slide 8): generalizes Vickrey to combinatorial auctions. Each winner pays the externality they impose on others (i.e., the welfare loss to the other agents from this winner's presence). **VCG is incentive-compatible (truthful).**

### 2.4 — Borda count + Plurality tactical voting (Module 8.3)

**Borda count** with m candidates: each voter ranks all candidates; a candidate gets m−1 points for each first-place vote, m−2 for each second, …, 0 for last. Sum across voters; highest total wins.

**Plurality tactical voting / strategic manipulation example pattern:**
- Voters: 40% rank A>B>C, 35% rank C>B>A, 25% rank B>C>A.
- **Plurality result (top-of-ballot only):** A=40, C=35, B=25 → A wins.
- **Tactical voting:** the 25% B-supporters realize B can't win; if they switch their reported top vote to C, C gets 35+25=60 → C wins, which they prefer over A. **This shows Plurality is manipulable.**
- **Compare with Borda on same profile:** points (3 candidates → 2/1/0). A: 40·2+35·0+25·0 = 80. B: 40·1+35·1+25·2 = 125. C: 40·0+35·2+25·1 = 95. → **B wins under Borda**, demonstrating Borda picks the broadly-acceptable Condorcet-like winner that Plurality misses.

(Numbers above are illustrative; the exam may give a different 3-candidate / 3-voter-bloc profile but the analytical pattern is identical.)

**Condorcet's paradox** (mentioned in Review): with cyclic preferences A>B>C, B>C>A, C>A>B, sequential majority pairwise voting produces a cycle — there is no Condorcet winner. Be ready to construct or recognize this.

### 2.5 — Contract Net 5 stages (Module 7) — verbatim memorization

1. **Recognition** — agent recognizes it has a task it cannot (or prefers not to) do alone.
2. **Announcement** — manager broadcasts a task announcement to potential contractors.
3. **Bidding** — contractors evaluate the announcement and submit bids.
4. **Awarding** — manager evaluates bids and awards the contract.
5. **Expediting** — chosen contractor performs the task and reports results.

If the exam asks for the protocol, write all five names IN ORDER. This is a free-points question.

---

## 3. Definitions to Drill (exact wording from Review and 202604)

**Multi-agent system (Module 6):** A system composed of multiple interacting intelligent agents that cooperate, coordinate, and negotiate. (Review slide 2: red bullet "Definition of multiagent systems" + red bullet "Interaction (cooperate, coordinate, and negotiate)".)

**Cooperative distributed problem solving — 3 stages (Module 7, Review slide 3, red):**
1. Problem decomposition
2. Sub-problem solution
3. Answer synthesis

**Three ways to handle inconsistency (Module 7, Review slide 5):**
1. Do not allow it.
2. Resolve inconsistency.
3. Build systems that degrade gracefully in the face of inconsistency.

**Coordination mechanisms (Module 7, Review slide 5):**
- Social norms and laws
- Joint intentions
- Mutual modelling
- Multiagent planning

**Solution concepts (Module 8.1, Review slide 6, ALL RED):**
- **Dominant strategy** — a strategy that is best for an agent regardless of what others do.
- **Nash equilibrium** — a strategy profile where no agent can unilaterally deviate and improve.
- **Pareto optimal** — an outcome where no agent can be made better off without making another worse off.
- **Strategies that maximize social welfare** — maximize the sum of all agents' utilities.

**Auction taxonomy axes (Module 8.2):** open vs sealed, first-price vs second-price, ascending (English) vs descending (Dutch), single-item vs combinatorial, private vs common value.

**Standard auctions (Review slide 8, red):**
- **English** — open, ascending, first-price.
- **Dutch** — open, descending, first-price (auctioneer drops price).
- **First-price sealed-bid** — sealed, single round, highest bidder pays own bid.
- **Vickrey** — sealed, single round, highest bidder pays second-highest bid. Truthful.

**Social choice model (Module 8.3, Review slide 9):** voters, outcomes/candidates, preferences. **Preference aggregation** via social welfare functions (output: full ranking) or social choice functions (output: single winner).

**Pareto property (voting):** if every voter prefers A to B, the aggregate must also rank A above B. (Red on Review.)

**Independence of Irrelevant Alternatives (IIA):** the social ranking of A vs B should depend only on individual rankings of A vs B, not on any other alternative C. (Red on Review. Arrow's impossibility theorem hinges on this.)

**Coalition formation (Module 8.4) — three issues:** Coalition structure generation; Coalition values; Dividing coalition values.

**AI Agent (Module 9 / 202604 slide 5):** "LLMs are general-purpose technology but stateless / ungrounded / knowledge-cutoff. **LLMs alone are not agents** — agents need to interact with external environments AND need internal mechanisms such as memory and reflection." Spectrum: **Chatbot (single response, no external action) → Workflow (predefined steps, deterministic routing) → Agent (dynamic next step, tool / memory / control loop)**.

**Four core components of an AI Agent (202604 slides 11–12, both red on Review slide 11):**
1. **Reflection** — checks errors and improves intermediate results.
2. **Tool use** — search engines, calculators, databases, APIs, code execution.
3. **Memory** — stores useful context, preferences, past results. Subdivides into short-term (current interaction) and long-term (across sessions).
4. **Planning** — breaks a long task into smaller steps; decompose / decide ordering / track progress.

(Note: 202604 slide 12 has typo "Panning" — it means "Planning".)

**Degrees of autonomy (202604 slide 10):** Low (model only suggests answers) → Medium (chooses tools but human approves) → High (executes multi-step workflows with limited supervision). Spectrum: Assistant → Tool user → Semi-autonomous → Autonomous.

---

## 4. Comparison Tables to Reproduce Verbatim

### 4.1 — Standard auction types (Module 8.2)

| Auction | Open/Sealed | Direction | Price paid | Truthful? |
|---|---|---|---|---|
| English | Open | Ascending | Final (highest) bid | Not strictly; weakly with private values it has truthful equivalent |
| Dutch | Open | Descending | Bid at which bidder accepts | Not truthful (strategic equivalence to first-price sealed) |
| First-price sealed-bid | Sealed | — | Own bid (highest) | **Not truthful** (incentive to shade bid below true value) |
| **Vickrey (second-price sealed-bid)** | Sealed | — | **Second-highest bid** | **Truthful** (dominant strategy: bid true value) |

### 4.2 — Voting procedures (Module 8.3)

| Procedure | How it works | Vulnerability / Note |
|---|---|---|
| **Plurality** | Each voter votes for top candidate; most votes wins | **Tactical voting / strategic manipulation** (red-flagged) |
| **Sequential majority election** | Pairwise majority votes in a fixed agenda (majority graph) | Agenda-dependent winner; Condorcet paradox if cyclic |
| **Borda count** | m candidates → m−1, m−2, …, 0 points by rank; sum points | Manipulable but tends to pick consensus winner; violates IIA |

**Desirable properties (always evaluate against):**
- Pareto property
- Independence of Irrelevant Alternatives (IIA)

(Arrow's theorem: no rank-aggregation rule with ≥3 alternatives can simultaneously satisfy unrestricted domain + Pareto + IIA + non-dictatorship.)

### 4.3 — Task sharing vs Result sharing (Module 7, Review slide 4)

| | Task sharing | Result sharing |
|---|---|---|
| Mechanism | Contract Net (5 stages) | Blackboard systems / Subscribe-notify pattern |
| Direction of flow | Tasks distributed downward | Partial results shared / pushed |
| Coordination | Negotiation via bidding | Shared workspace or pub-sub |

### 4.4 — Chatbot vs Workflow vs Agent (202604 slide 5)

| | Chatbot | Workflow | Agent |
|---|---|---|---|
| Behaviour | Single response | Predefined steps | Dynamic next step |
| External action | No | Deterministic routing | Tool / memory / control loop |
| Adaptivity | None | Fixed | High |

### 4.5 — Outcome reward vs Process reward (202604 slides 32–33) — POTENTIALLY OUT OF SCOPE per slide 25 exclusion, but if examined:

| | Outcome reward | Process reward |
|---|---|---|
| When assigned | Only at final outcome | At intermediate actions |
| Granularity | Coarse | Fine-grained |
| Reward design | Simple, easy to scale | Harder, may be noisy/subjective |

(Skip this table unless the exam explicitly asks about it — RL is excluded.)

---

## 5. Lecturer's Explicit Exam Hints

**Direct hints (verbatim or near-verbatim from the slides):**
- Title of MAS Review.pdf: **"SUMMARY OF THE 2nd HALF"** — entire deck is exam revision material for the second half of the course.
- 202604 Agents.pdf slide 25: **"Reinforcement Learning [Not covered in exam]"** in red. → PPO, GRPO, MDP formal training loop, GAE, clipped objective, outcome/process reward design — all OUT.
- All red-text bullets across MAS Review = explicit emphasis. Black bullets = breadth (likely coverage check, not deep numeric questions).

**Strong hints by repetition (topics covered in BOTH MAS Review red bullets AND given a full slide cluster in 202604):**
- AI Agent definition + core components (Review slide 11 red + 202604 slides 5–24 = entire Part I).
- Multi-agent collaboration (touched on Review slide 2 + 202604 slides 22–24 with AutoGen examples).

**Hints by absence (likely NOT exam):**
- The big push on FinAgent (slide 39) and Cradle (slide 40) at the end of 202604 — these are the lecturer's research showcase. Likely just acknowledgment slides, not testable.
- Reflection-with-external-feedback (slide 14), Multiple tools (slide 16), Examples of Tools list (slide 17): general illustrations, not red-flagged. Memorize the 4-component framing only.

**Confidence ranking of predictions:**
1. **(95% confidence)** A 3-player coalition / Shapley value computation question. Red-flagged twice.
2. **(90%)** A Vickrey-vs-other-auction comparison or Vickrey truthfulness short-proof.
3. **(85%)** A voting profile question that asks you to compute Plurality vs Borda outcomes AND identify a tactical-voting opportunity.
4. **(80%)** A 2x2 payoff matrix where you identify dominant strategy / NE / Pareto optimal / social welfare. The exact PD numbers may reappear (-1,-1)/(4,0)/(0,4)/(2,2).
5. **(70%)** A short-answer asking you to list Contract Net's 5 stages or the 3 stages of cooperative distributed problem solving.
6. **(60%)** "What distinguishes an LLM from an AI Agent? Name and briefly describe the four core components of an AI Agent." (Module 9 short-answer.)

---

## Time-allocation recommendation (limited prep time)

| Priority | Time share | Topic |
|---|---|---|
| **Must-do** | 35% | Coalition / Shapley (drill 3-player example end-to-end + memorize 4 properties + Core definition) |
| **Must-do** | 25% | Auctions (4 types + Vickrey truthfulness proof + VCG one-liner) |
| **Must-do** | 20% | Voting (Plurality tactical example + Borda compute + Pareto/IIA definitions + Condorcet paradox) |
| Should-do | 10% | Game theory solution concepts on the Review slide 7 PD matrix |
| Should-do | 5% | Contract Net 5 stages + CDPS 3 stages + AI Agent 4 components (pure memorization) |
| Skip | 0% | PPO/GRPO/GAE/MDP loop from 202604 Part II (explicitly excluded) |
| Skim only | 5% | MAS definitions, applications, multi-agent collaboration types (breadth questions) |

---

## File paths

- Source 1: `/Users/studentpang/Desktop/NTU study/Y4S2/SC4003 Intelligent Agents/MAS Review.pdf`
- Source 2: `/Users/studentpang/Desktop/NTU study/Y4S2/SC4003 Intelligent Agents/202604 Agents.pdf`
- Underlying module decks (for deeper drill on §2 worked examples):
  - `Module 7 - Cooperative MAS.pdf` — Contract Net details
  - `Module 8.1 - Game theory foundation.pdf` — solution concepts, more PD variants
  - `Module 8.2 - Auction.pdf` (54 pages) — Vickrey proof, VCG examples
  - `Module 8.3 - Voting.pdf` (28 pages) — Borda, Plurality, IIA, Pareto, Condorcet
  - `Module 8.4 - Coalition formation.pdf` (24 pages) — Shapley worked examples, Core, induced graph
- Output: `/Users/studentpang/Desktop/NTU study/Y4S2/SC4003 Intelligent Agents/exam-prep/02-review-intel.md` (this file)
