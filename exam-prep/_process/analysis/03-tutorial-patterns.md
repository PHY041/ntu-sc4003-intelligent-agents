# SC4003 Tutorial Patterns — Exam Prep Extraction

Source: `Tutorials/CZ4046-CSC416-Tutorial1-5(1).pdf` + `Tutorial{1..5}_Answers_Student.docx`
Note: SC4003 = old code CZ4046 / CSC416. Tutorials cover modules 1–4 (single-agent); modules 5–8 (MAS, game theory, auctions, voting, coalitions) are **not** in these tutorials → check past papers for those.

---

## Tutorial 1 — Introduction to Intelligent Agents

**Topic:** agent definitions, autonomy vs intelligence, environment formalism, runs, expected utility of an agent.

**Representative problem patterns:**
1. **Conceptual essay (low computational, high words):** "Compare Delegation vs Intelligence trends" / "give a real-world MAS application + research issues" / "Tileworld balance proactive vs reactive."
2. **Compute all runs of an agent in a non-deterministic environment** given Env = ⟨E, e₀, τ⟩ and a deterministic agent function Ag(eᵢ) = αᵢ. Branch on every non-deterministic τ. Runs end when no τ is defined for the current (state, action).
3. **Compute Expected Utility EU(Ag) = Σ P(r|Ag,Env)·U(r)** and compare two agents to pick the optimal one.

**Worked example (Q4) — exact setup:**
- E = {e₀…e₆}, transitions τ(e₀,α₀)={e₁}, τ(e₀,α₁)={e₂,e₄}, τ(e₁,α₃)={e₃}, τ(e₂,α₂)={e₃,e₅}, τ(e₃,α₂)={e₅,e₆}.
- Ag1: e₀→α₀, e₁→α₃, e₃→α₂.  Ag2: e₀→α₁, e₂→α₂, e₃→α₂.
- |r| = number of states in run. P(r|Ag1)=8/|r|², P(r|Ag2)=|r|/13, U(r)=2+|r|.
- Result: Ag1 has 2 runs of length 4; EU(Ag1)=6. Ag2 has 4 runs (lengths 3,4,4,2); EU(Ag2)=71/13≈5.46. **Ag1 optimal.**

**Student's answer quality:** Long, well-structured, arithmetic correct, sanity-checks Σ P(r)=1. **Comfortable area.**

---

## Tutorial 2 — Agent Utility (Decision Theory under Uncertainty)

**Topic:** EMV vs Expected Utility, risk attitude, exponential utility U(x) = −e^(−x/R), solving for indifference R.

**Representative problem patterns:**
1. **Compute EMV** for a lottery + decide rationality of buying given a utility constraint (risk-neutral vs risk-seeking dichotomy).
2. **Apply U(x) = −e^(−x/R)** to compare a certain payoff vs a lottery; pick the higher EU. Identify risk-aversion direction.
3. **Solve for R** that makes an agent indifferent between certain $X and a 50/50 lottery — set U(certain) = EU(lottery), solve numerically (try-and-iterate or quintic substitution).

**Worked example (Q1):** ticket $1, prizes $10 @ 1/50 and $1M @ 1/2,000,000.
- EMV = (1/50)·10 + (1/2,000,000)·1,000,000 = $0.20 + $0.50 = **$0.70** (net −$0.30 vs $1 cost).
- Under linear U with U($k+10)=10·U($k+1) → EU(buy)=−0.30u < 0 → irrational under risk-neutral. Rational only with sufficiently convex U at the $1M tail.

**Worked example (Q2a):** R=$500, choose certain $500 vs 60% $5000 / 40% $0.
- U($500) = −e^(−1) = **−0.3679**.  EU(lottery) = 0.6·(−e^(−10)) + 0.4·(−1) ≈ **−0.4000**.
- A > B → **Mary takes the certain $500** (risk-averse).

**Worked example (Q2b):** find R s.t. U($100) = 0.5·U($500) + 0.5·U($0).
- Equation: e^(−100/R) = 0.5·e^(−500/R) + 0.5. Substitute y = e^(−100/R), e^(−500/R)=y⁵ → y = 0.5y⁵ + 0.5.
- Numerical search: R ≈ **153** (3 sig figs).

**Student's answer quality:** Q2a is clean and fast. Q2b: shows iterative numerical search rather than a closed form — **fine but slow under exam time pressure.** Need to memorise the substitution trick (y, y⁵).

---

## Tutorial 3 — Agent Simple Decision Making (Decision Networks)

**Topic:** decision networks (decision/chance/utility nodes), expected utility via law of total probability, Value of Information (VOI) via Bayesian updating.

**Representative problem patterns:**
1. **Draw a decision network** with decision □, chance ○, utility ◇ nodes — list edges and what each represents.
2. **Compute EU(decision)** by marginalising chance variables: EU(d) = Σ P(outcome|d)·U(outcome).  Heavy use of law of total probability: P(P|B) = Σₘ P(P|B,m)·P(m|B).
3. **VOI / sequential decision with test:** compute posterior via Bayes given test outcome, decide for each branch (pass/fail), then compute expected value of testing strategy and compare to no-test baseline.

**Worked example (Q1) — Sam textbook:** B (buy −$100 / not 0), M, P (pass +$2000).
- P(p|b,m)=0.9, P(p|b,¬m)=0.5, P(p|¬b,m)=0.8, P(p|¬b,¬m)=0.3, P(m|b)=0.9, P(m|¬b)=0.7.
- P(p|b) = 0.9·0.9 + 0.5·0.1 = **0.86** → EU(B) = −100 + 0.86·2000 = **$1620**.
- P(p|¬b) = 0.8·0.7 + 0.3·0.3 = **0.65** → EU(¬B) = 0.65·2000 = **$1300**.
- **Buy the book.** ΔEU = $320.

**Worked example (Q2) — used car c1:** cost $1500, value $2000 if q+, repair $700 if q−, prior P(q+)=0.7. Test t1 costs $50, P(pass|q+)=0.8, P(pass|q−)=0.35.
- No-test: E(buy) = 0.7·500 + 0.3·(−2200) = **−$310** → don't buy ($0 baseline).
- P(pass) = 0.8·0.7 + 0.35·0.3 = 0.665. P(q+|pass) = 0.56/0.665 = **0.842**. P(q+|fail) = 0.14/0.335 = **0.418**.
- E(buy|pass) = 0.842·500 + 0.158·(−2200) = **+$73** → buy if pass.
- E(buy|fail) = 0.418·500 + 0.582·(−2200) = **−$1071** → don't buy if fail.
- E(test strategy) = −50 + 0.665·73 + 0.335·0 = **−$1.46** vs no-test $0 → **don't test, don't buy.** Test has negative VOI here.

**Student's answer quality:** Strong. Bayes inversion done correctly, VOI logic explicit. **Comfortable area.**

---

## Tutorial 4 — Agent Complex Decision Making (MDPs)

**Topic:** Markov Decision Processes, Bellman equation, **Policy Iteration** (evaluation + improvement), undiscounted MDP with absorbing terminal.

**Representative problem patterns:**
1. **Qualitative reasoning** about optimal policy: identify which actions reach terminal, which loop forever, compare per-step costs, conclude.
2. **Policy evaluation:** for fixed policy π, solve V^π(s) = R(s) + γ Σ P(s'|s,π(s))·V^π(s'). Linear system; γ=1 in undiscounted. Each absorbing-state self-loop equation reduces to V = R/(1−P_self_loop) when terminal is reached with prob P=1−P_self_loop.
3. **Policy improvement:** compute Q(s,a) = R(s) + γ Σ P(s'|s,a)·V^π(s') for every action and pick argmax. Iterate until policy unchanged.

**Worked example (Q1):** 3-state undiscounted MDP. R(s₁)=−1, R(s₂)=−2, R(s₃)=0 terminal. Action a swaps s₁↔s₂ (0.8/0.2). Action b: 0.1 to s₃, 0.9 stay.
- Initial π₀(s₁)=π₀(s₂)=b. Evaluation: 0.1·V(s₁)=−1 → V(s₁)=**−10**.  0.1·V(s₂)=−2 → V(s₂)=**−20**.
- Improvement at s₁: Q(s₁,a)=−1+0.8·(−20)+0.2·(−10)=**−19**, Q(s₁,b)=**−10** → keep b.
- Improvement at s₂: Q(s₂,a)=−2+0.8·(−10)+0.2·(−20)=**−14**, Q(s₂,b)=**−20** → switch to a.
- Re-evaluate π₁=(b,a): V(s₁)=−10, V(s₂)= (−2−8)/0.8 = **−12.5**.
- Re-improvement: Q(s₁,a)=−13, Q(s₁,b)=−10 → b. Q(s₂,a)=−12.5, Q(s₂,b)=−13.25 → a. **Stable.**
- **Optimal: π*(s₁)=b, π*(s₂)=a; V*(s₁)=−10, V*(s₂)=−12.5.**
- Insight: from s₂ (high cost), it's cheaper to first slide to s₁ then try terminal, rather than dwell in s₂.

**Student's answer quality:** Mechanically correct, all Bellman algebra explicit. **Comfortable.** This is the most exam-likely computational pattern.

---

## Tutorial 5 — Agent Architecture (BDI + Deductive Agents)

**Topic:** Practical reasoning agent (BDI) control loop and its problems; deductive agent with logical KB Δ and inference ⊢_ρ.

**Representative problem patterns:**
1. **Explain BDI control loop functions:** brf, options, filter, plan — what each takes, returns, and how outputs chain.
2. **Critique the BDI loop:** name 4–5 problems (overhead of full deliberation, no reactivity, no plan monitoring, no intention reconsideration, no failure handling) + a fix for each.
3. **Identify agent type from pseudo-code** (deductive / model-based / goal-based) and explain ρ (rules), ⊢_ρ (provability), Δ (KB), Do(a) (action effect on Δ).
4. **List limitations of deductive agents in dynamic environments:** frame problem, ramification problem, incomplete information, computational intractability, no uncertainty, no learning.

**Note:** No numerical computation — pure essay.

**Student's answer quality:** Long and structured, but this is essay territory — examiner will judge whether explanations are crisp. Ensure you can **name** the canonical problems (frame, ramification, qualification) without inventing them.

---

## Drill problems for the exam (redo from scratch — set a timer)

**DRILL 1 (Tut 1 Q4) — Expected utility of two agents.**
Env: E={e₀…e₆}; τ(e₀,α₀)={e₁}; τ(e₀,α₁)={e₂,e₄}; τ(e₁,α₃)={e₃}; τ(e₂,α₂)={e₃,e₅}; τ(e₃,α₂)={e₅,e₆}.
Ag1: e₀→α₀, e₁→α₃, e₃→α₂. Ag2: e₀→α₁, e₂→α₂, e₃→α₂.
P(r|Ag1)=8/|r|², P(r|Ag2)=|r|/13, U(r)=2+|r|.
**Tasks:** (a) enumerate runs; (b) EU(Ag1), EU(Ag2); (c) which is optimal?
*Target:* 12 minutes.

**DRILL 2 (Tut 2 Q2b) — Find risk tolerance R.**
Indifference between $100 certain and 50/50 lottery (win $500 / win $0) under U(x)=−e^(−x/R).
Set up the equation, substitute y=e^(−100/R), solve numerically. Get R to 3 sig figs.
*Target:* 10 minutes.

**DRILL 3 (Tut 3 Q1) — Decision network EU computation.**
Decision B (cost −$100 if buy), chance M, chance P (reward $2000 if pass). P(p|b,m)=0.9, P(p|b,¬m)=0.5, P(p|¬b,m)=0.8, P(p|¬b,¬m)=0.3, P(m|b)=0.9, P(m|¬b)=0.7.
**Tasks:** draw network, compute EU(B), EU(¬B), recommend.
*Target:* 10 minutes.

**DRILL 4 (Tut 3 Q2) — VOI for the used car (the hardest one).**
Car c1 prior P(q+)=0.7. Buy: $2000 if q+, repair $700 if q−, cost $1500. Test costs $50, P(pass|q+)=0.8, P(pass|q−)=0.35.
**Tasks:** (a) E(buy | no test); (b) Bayes posteriors P(q+|pass), P(q+|fail); (c) optimal action per branch; (d) overall E(test strategy) vs no-test → recommend.
*Target:* 18 minutes.

**DRILL 5 (Tut 4 Q1) — Policy iteration on 3-state MDP.**
Undiscounted, R=(−1,−2,0), terminal s₃. Action a swaps s₁↔s₂ (0.8/0.2 stay). Action b: 0.1→s₃, 0.9 stay. Start π₀=(b,b).
**Tasks:** (a) qualitative analysis; (b) full policy iteration with each evaluation and improvement step until convergence; (c) report V*(s₁), V*(s₂) and π*.
*Target:* 20 minutes.

---

## Weak areas to revisit

1. **T2 Q2b numerical R-solving** — student brute-forces R=200, 180, 165, 155, 153. Under exam pressure this eats time. **Memorise** the y-substitution: e^(−100/R)=y, e^(−500/R)=y⁵, equation 0.5y⁵ − y + 0.5 = 0; observe y≈0.52 → R = −100/ln(0.52) ≈ 153. Practise to land on R in ≤2 trials.

2. **T2 Q1 utility constraint U($k+10)=10·U($k+1)** — student moves quickly past the formal "rationality equation" the question explicitly asks for. The exam version will demand you write the inequality `Σ P(outcome)·U(wealth) > U($k)` with the constraint plugged in. Practise the formal equation, not just the conclusion.

3. **T5 (BDI / deductive agent limitations)** — answers are *long* but list-heavy. Risk: under time pressure, student may write fluff. Drill the canonical names: **frame problem, ramification problem, qualification problem, intention reconsideration, plan monitoring, commitment strategies (blind/single-minded/open-minded)**. Be able to give a 1-sentence definition of each on demand.

4. **T1 essay parts (Q1–Q3)** — generic but student's answers are verbose. The exam likely wants a sharp compare/contrast in bullet form, not 200 words on each side. Trim to: definition, 2 traits, 1 example, 1 contrast point.

5. **Decision network drawing** — student describes nodes/edges in text but didn't actually draw. The exam paper may explicitly require a diagram. Practise drawing fast: rectangle (decision), oval (chance), diamond (utility) + directed edges with information arcs from chance → decision when known at decision time.

**Strongest area:** Tutorial 4 (MDP / policy iteration). Mechanical confidence. Answers are clean.

**Weakest area:** Tutorial 5 (BDI essays + deductive limitations). Not because the student is wrong, but because long essay answers under exam pressure tend to lose marks for lack of crispness. Build a tight cheat-sheet of 5 BDI problems × 5 deductive limitations = 10 named items, 1 line each.

---

## Computation patterns (memorise these recipes)

### Pattern A — Expected utility of an agent given Env (Tut 1)
1. Enumerate runs by tracing Ag(state) action through τ; branch on every non-deterministic τ.
2. Each run terminates when no τ is defined for (current state, agent's action).
3. Compute |r| = number of states in run.
4. EU(Ag) = Σ_r P(r|Ag,Env) · U(r). **Sanity check:** Σ P(r) over runs of one agent should equal 1.

### Pattern B — Expected Utility under exponential utility U(x)=−e^(−x/R) (Tut 2)
1. Plug each outcome into U.  Note U is always negative; "higher" means closer to 0.
2. EU(lottery) = Σ pᵢ · (−e^(−xᵢ/R)).  Compare to U(certain).
3. **For indifference R:** set U(certain) = EU(lottery); substitute y = e^(−small/R) so larger payoff becomes y^k; solve quintic / iterate. Then R = −small / ln(y).

### Pattern C — Decision network expected utility (Tut 3 Q1)
1. For each decision value d, marginalise hidden chance vars: P(outcome|d) = Σ_h P(outcome|d,h)·P(h|d).
2. EU(d) = Σ_outcome P(outcome|d) · U(outcome) + (deterministic decision-cost from utility node).
3. Pick argmax_d EU(d).

### Pattern D — Value of Information / sequential test decision (Tut 3 Q2)
1. Compute prior expected gain of each terminal action (buy / not buy) without info.
2. For each test outcome o: P(o) by total prob; posterior P(state|o) by Bayes.
3. For each o, compute optimal terminal action and its expected value V*(o) = max(E(buy|o), 0).
4. E(test strategy) = −cost_of_test + Σ_o P(o) · V*(o).
5. Test only if E(test strategy) > E(no test).

### Pattern E — Policy Iteration (Tut 4)
1. **Evaluate** π: solve linear system V^π(s) = R(s) + γ Σ P(s'|s,π(s))·V^π(s'). With self-loops, isolate V on LHS: (1 − γ·P_self)·V(s) = R(s) + γ·Σ_{s'≠s}P(s'|s,π)·V(s').
2. **Improve** π: for every (s,a), Q(s,a) = R(s) + γ Σ P(s'|s,a)·V^π(s'). New π(s) = argmax_a Q(s,a).
3. Iterate (1)→(2). Stop when π unchanged. Report V* = last evaluation; π* = stable policy.

### Pattern F — Bayes inversion (used everywhere)
P(state | evidence) = P(evidence | state) · P(state) / P(evidence), where P(evidence) = Σ_state P(evidence | state) · P(state).
*Always verify posterior probs sum to 1 across the hidden variable.*

---

End — built from official tutorial 1–5 PDF + student's worked .docx solutions.
