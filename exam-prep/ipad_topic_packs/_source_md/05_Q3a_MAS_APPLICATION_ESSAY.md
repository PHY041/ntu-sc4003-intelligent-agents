---
title: "SC4003 Pack 05 — Q3(a) MAS Application Essay (5-6 marks every year)"
subtitle: "8-bullet template + 5 year topic history + LLM-MAS angle"
geometry: margin=0.7in
fontsize: 11pt
mainfont: "Helvetica"
header-includes:
  - \usepackage{fancyhdr}
  - \pagestyle{fancy}
  - \fancyhead[L]{SC4003 Pack 05 — MAS Application Essay}
  - \fancyhead[R]{\thepage}
---

# Why this pack

**Q3(a) is GUARANTEED every year (5/5 papers).** Format: "List and briefly explain a few key MAS ideas to build [current-year hot AI app]."

5-year topic history:
- AY1819: StarCraft agents
- AY2021: COVID hospital robots
- AY2122: Post-pandemic supply chain
- AY2223: Google Research Football
- AY2324: LLM-powered multi-agent systems

**For AY2425 expect:** likely LLM/agentic AI variant continuation, OR a fresh hot topic (autonomous vehicles, smart cities, financial trading bots, AI assistants).

---

# The 8-Bullet Template (memorize, deploy any year)

When asked, pick **3-4 bullets** and customize 1 line each to the year's app context.

| # | Bullet | Use when... | 1-line application |
|---|--------|-------------|--------------------|
| 1 | **Communication** (speech acts, KQML/FIPA-ACL, shared ontology) | Agents must coordinate via messages | "Agents share a common ontology + structured message format to ensure interoperability." |
| 2 | **Cooperation / Coordination** (joint intentions, mutual modelling, social norms, multi-agent planning) | Agents must work together towards a goal | "Joint intentions ensure agents commit to a shared plan; mutual modelling lets each predict others' moves." |
| 3 | **Negotiation** (Contract Net for tasks; auctions for resources) | Agents trade tasks or resources | "Contract Net allocates sub-tasks via announce-bid-award; auctions allocate scarce resources." |
| 4 | **Game-theoretic strategy** (NE, dominant strategy, mechanism design) | Agents are self-interested | "Mechanism design ensures truthful reporting (e.g., Vickrey)." |
| 5 | **Coalition formation** (Shapley payoff distribution, core stability) | Agents form groups for joint task | "Shapley value fairly distributes joint reward; core ensures coalition stability." |
| 6 | **Voting / consensus** (Borda, plurality, decision aggregation) | Agents must agree on shared decision | "Borda count aggregates ranked preferences when agents disagree." |
| 7 | **Reactive vs deliberative architecture** (real-time vs strategic) | Real-time response + long-term planning | "Reactive layer for immediate response; deliberative layer for long-term planning." |
| 8 | **Learning + adaptation** (RL, opponent modelling) | Agents improve from experience | "Q-learning lets each agent improve policy via reward feedback." |

**Bonus 9:** **Imperfect information** (POMDPs, belief modelling) — when agents can't observe full state.

---

# AY2324 LLM-Powered MAS Specific Angles (likely re-asked 2425)

## Question (verbatim)

"Building agents with LLM (large language model) is now a very hot area in AI. In an LLM-powered autonomous agent system, LLM functions as an agent's brain, complemented by several key components such as planning, memory and tool use. List and briefly explain at least three key ideas we discussed in the course which can be used to build a successful LLM-powered multi-agent system." (6 marks)

## Recommended answer (4 ideas, ~1.5 marks each)

### 1. Communication via natural language + structured tool-calling

LLM agents communicate naturally but need a **shared ontology** (function-calling JSON schema, OpenAI tool API, Anthropic MCP). This ensures interoperability — analogous to FIPA-ACL but with natural language as the surface.

### 2. Negotiation via Contract Net

A **manager LLM** decomposes a complex task and broadcasts sub-tasks; **contractor LLMs** evaluate based on their tool capabilities and bid; awarded contractors execute independently. Enables hierarchical task decomposition (e.g., AutoGen, LangGraph hierarchical agents).

### 3. Role specialization (heterogeneous agents)

Different LLM agents are instantiated with different system prompts: **planner / executor / critic / memory-keeper**. This mirrors the deliberative + reactive split. Each role has its own context window and toolset. (e.g., MetaGPT roles: PM/Architect/Engineer/QA.)

### 4. Memory + belief revision

Persistent state across turns mirrors classical agent **belief revision function** (brf). Long-term memory (vector stores) + short-term memory (context window) ensure rationality across long-horizon tasks. **Reflection** loop (review previous outputs and self-correct) leverages the same intuition as policy improvement in MDP.

### (Optional 5) Game-theoretic mechanism design

When LLM agents represent self-interested principals (e.g., negotiation bots), use **truthful mechanisms** (Vickrey, VCG) so no agent gains by manipulating its inputs to the protocol.

---

# Generic Answer Skeleton (use for any year)

> "Several key MAS ideas from the course can be applied to build a successful [APP]:
>
> **1. [Bullet name].** [1-line MAS concept]. **In [APP] context:** [1-line application].
>
> **2. [Bullet name].** [1-line MAS concept]. **In [APP] context:** [1-line application].
>
> **3. [Bullet name].** [1-line MAS concept]. **In [APP] context:** [1-line application].
>
> **4. [Bullet name].** [1-line MAS concept]. **In [APP] context:** [1-line application]."

**Marks distribution:** typically 5-6 marks → 3-4 bullets × ~1.5 marks each.

---

# Year-by-year answer outlines

## AY1819 — StarCraft agents

- **Reactive vs deliberative:** units need fast micro (reactive) + strategy planning (deliberative).
- **Communication / shared ontology:** units share map info, enemy positions.
- **Coordination:** joint intentions for army formations; multi-agent planning for builds.
- **Learning:** opponent modelling, RL for unit micro.

## AY2021 — COVID hospital robots

- **Cooperation / coordination:** robots avoid collisions; share patient state.
- **Negotiation (Contract Net):** task allocation among multi-robot fleet.
- **Communication:** shared ontology of patients + tasks.
- **Reactive layer:** safety-critical immediate response (collision avoidance).

## AY2122 — Post-pandemic supply chain

- **Negotiation (auctions):** allocate scarce resources (warehouse space, trucks).
- **Coalition formation:** smaller suppliers form groups for bulk buying.
- **Game-theoretic mechanism design:** truthful contracts despite self-interest.
- **Learning:** demand forecasting via RL.

## AY2223 — Google Research Football (RoboCup-style)

- **Joint intentions:** team-level play strategies.
- **Reactive control:** ball control, dribbling.
- **Mutual modelling:** predict teammate / opponent positions.
- **Voting / consensus:** when team strategy is ambiguous (rare).

---

# Recall card

- [ ] 8-bullet template (Communication / Cooperation / Negotiation / Game theory / Coalition / Voting / Architecture / Learning)
- [ ] Recipe: pick 3-4 + 1-line application each
- [ ] LLM-MAS specific 4 ideas (Comm + CN + Roles + Memory)
- [ ] Marks expected: 5-6
