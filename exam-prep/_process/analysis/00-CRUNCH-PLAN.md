# SC4003 — 考前 6 小时极限作战计划

**Now: 2026-04-29 10:15 AM. Exam: 17:00-19:00 today, Hall A-Foyer B1 Nanyang Auditorium, Seat 6.**

**完全闭卷。无 cheat sheet。一切靠脑子。** 计算器 + 笔 + ID 卡。

---

## TL;DR — 执行不思考

| 时段 | 时长 | 任务 | 成败标准 |
|------|------|------|---------|
| 10:15 – 12:30 | **2h15min** | **BO AN 半场猛攻**（Shapley → Auctions → Voting → PD matrix）| 能默写 4 个 Shapley 性质 + 4-auction 表 + Bo An's PD 答案 |
| 12:30 – 13:00 | 30min | 午饭 + 边吃边背 named lists（Contract Net 5 + AI Agent 4 + Bo An PD）| 闭眼复述无误 |
| 13:00 – 15:00 | **2h** | **ZHANG JIE 半场**（Subsumption → MDP/Policy Iteration → 5 env props → AGENT0 → 6 axioms）| 能默写 Brooks 3 theses + Mars Explorer 5 rules |
| 15:00 – 16:00 | 1h | **全量 memorization 速通**（按下面 §3 清单逐项默写）| 18 项全过 |
| 16:00 – 16:30 | 30min | 收拾东西 + 洗脸 + 检查 ID + 平复心情 | 别背了，别背了 |
| 16:30 – 17:00 | 30min | 到 Hall A-Foyer，找 Seat 6，深呼吸 | 早到 = 状态稳 |
| 17:00 – 19:00 | 2h | **考试**（4 题 ALL，~30min/题）| 见 §5 战术 |

---

## §1 — 核心心法（5 条铁律）

1. **闭卷 ≠ 全背公式。闭卷 = 会写 named list + 会复述结构。** 公式（Bellman、Shapley、Borda）记住，但**长篇推理不要硬记**——记住 recipe，考试现场推。
2. **Named list 是最高 ROI 的考点**。Contract Net 5 stages、Brooks 3 theses、AI Agent 4 components、6 rationality axioms——每个都是 4-6 分送分题，**必须 100% 过**。
3. **不要追求完美**。剩 6 小时，目标是**每个 Tier 1 都能写 60% 分**，不是某一个写 100%。
4. **疲劳是敌人**。SC4021 昨天考完，你已经掉了一档电。**12:30 必须吃午饭，15:00 之后不再吸收新内容**。
5. **A4 cheat sheet 文件 (`05-cheat-sheet.md`) 现在是 STUDY GUIDE 不是带进考场的东西**。把它当成标准答案，对着背、对着默写，闭眼复述能过就行。

---

## §2 — Block 1 (10:15-12:30)：Bo An 半场猛攻

### 10:15-11:00 (45min) — Shapley value（必爆 95%）

**任务：**
1. 打开 `02-review-intel.md` §2.2，背：Shapley 公式 + n=3 weights (1/3, 1/6, 1/3) + 4 properties + Core 定义。
2. 自己造一个 3-player 例子，从头算到底：
   ```
   v({})=0, v({1})=10, v({2})=20, v({3})=30,
   v({1,2})=40, v({1,3})=50, v({2,3})=70, v({1,2,3})=100
   ```
   - 用 6 个 permutations 算 φ₁, φ₂, φ₃
   - 用 weight 公式 (1/3, 1/6, 1/3) 验证
   - sanity check: Σ φᵢ = 100 ✓
   - 检查 (φ₁, φ₂, φ₃) 是否在 Core 内（验证每个 coalition）
3. 闭书默写 4 个 properties + Core 定义。

**通过标准：** 不查任何资料，能从空白纸开始算完上面这个例子，并解释 4 个 properties。

### 11:00-11:45 (45min) — Auctions（90% 概率）

**任务：**
1. 背 `05-cheat-sheet.md` §2 的 4-auction table（English/Dutch/FPSB/Vickrey × Open-Sealed × Direction × Pays × Truthful）。
2. 写出 Vickrey truthfulness proof 完整版（b > v / b < v / b = v 三 case）。**写两遍**，第二遍闭书。
3. 背 VCG 一句话定义：generalize Vickrey to combinatorial; winner pays externality on others; incentive-compatible.

**通过标准：** 能徒手画 4-row table + 写出 Vickrey proof。

### 11:45-12:15 (30min) — Voting（85% 概率）

**任务：**
1. 背 Borda 公式 (m-1, m-2, ..., 0)。
2. 做 `02-review-intel.md` §2.4 的完整例子（40% A>B>C, 35% C>B>A, 25% B>C>A）：算 Plurality 和 Borda 各自胜者，识别 tactical voting 路径。
3. 背 Pareto property + IIA 定义（**verbatim**）。
4. 画 Condorcet's paradox 例子（cyclic preferences A>B>C / B>C>A / C>A>B）。

**通过标准：** 给一个新的 voter profile，能 5 分钟内算出 Plurality + Borda 结果。

### 12:15-12:30 (15min) — PD matrix + 三大救援

**任务：**
1. 背 Bo An's PD matrix（**注意非标**）：(-1,-1)/(4,0)/(0,4)/(2,2)。
2. 默写：DS for both = defect; NE = (D,D); Pareto-optimal = (C,C), (D,C), (C,D); Social welfare max = (C,C) and (D,C) tie at 4.
3. 背 3 个 cooperation recovery names: **program equilibria, mediators, shadow of the future**.

**通过标准：** 闭眼复述完整答案。

---

## §3 — Block 2 (13:00-15:00)：Zhang Jie 半场

### 13:00-13:45 (45min) — Subsumption（最强 first-half essay）

**任务：**
1. 背 `05-cheat-sheet.md` §15：
   - Brooks 3 theses（无 representation / 无 abstract reasoning / emergent）
   - 2 key ideas（situatedness/embodiment / emergence）
   - 5 advantages（Simplicity/Economy/Tractability/Robustness/Elegance）
   - 5 limitations
   - **Steels' Mars Explorer 5 rules in priority order**
2. 写一个完整模拟答题（15min, no notes），格式：
   - 1 段：定义 + Brooks 是谁
   - 1 段：3 theses
   - 1 段：5 advantages（bullet）
   - 1 段：5 limitations（bullet）
   - 1 段：Mars Explorer 5 rules

**通过标准：** 15min 写完一个完整答案。

### 13:45-14:15 (30min) — MDP / Policy Iteration（高概率计算题）

**任务：**
1. 重做 `03-tutorial-patterns.md` Drill 5（3-state MDP, 20min target → 这次目标 18min）。
2. 不要写新例子，时间不够；**只确认 recipe**：
   - Bellman: V^π(s) = R(s) + γ Σ P(s'|s,π(s))·V^π(s')
   - 对 self-loop: (1-γ·P_self)·V(s) = R(s) + γ·Σ_{s'≠s} ...
   - Improvement: Q(s,a) = R(s) + γ Σ P·V^π; new π = argmax_a Q

**通过标准：** 18min 内重做 Drill 5 得到正确答案 V*(s₁)=-10, V*(s₂)=-12.5。

### 14:15-14:45 (30min) — 5 environment props + AGENT0 + 6 axioms

**任务：**
1. **5 environment properties**（verbatim）+ chess vs taxi classification（cheat sheet §17）
2. **AGENT0**：4 components + 3-part commitment rule + 3 message types（cheat sheet §14）
3. **6 rationality axioms**（cheat sheet §18）— 全部默写一遍

**通过标准：** 三个 list 全部闭书默写无误。

### 14:45-15:00 (15min) — BDI 闪电过

**任务：**
1. BDI control loop V1（6 步）+ 4 functions（brf/options/filter/plan）
2. Deductive agent algorithm（ρ, Δ, ⊢_ρ）+ 3 problems + 3 solutions
3. Practical reasoning 2 activities：deliberation (→intentions) + means-ends (→plan)

**通过标准：** 能 1 段话讲清 BDI 是什么。

---

## §4 — Block 3 (15:00-16:00)：全量 memorization 速通

**操作：** 拿白纸 + 笔，按下面顺序闭书默写。**写不出来的当场翻 cheat sheet 看一眼，写在纸上，5min 后再考一次。**

### 必过清单（18 项）

#### Bo An 半场 (10 项)
1. ☐ Shapley 公式 + n=3 weights (1/3, 1/6, 1/3)
2. ☐ Shapley 4 properties (efficiency / symmetry / dummy / additivity)
3. ☐ Core 定义（efficient + coalition-stable）
4. ☐ 4-auction table（English/Dutch/FPSB/Vickrey × 4 列）
5. ☐ Vickrey truthfulness proof（b>v / b<v）
6. ☐ Borda 公式 + Pareto + IIA
7. ☐ Bo An's PD matrix + 4 solution concepts 答案
8. ☐ 3 cooperation recovery（program equilibria / mediators / shadow of future）
9. ☐ Contract Net 5 stages（Recognition→Announcement→Bidding→Awarding→Expediting）
10. ☐ AI Agent 4 components（Reflection/Tool use/Memory/Planning）

#### Zhang Jie 半场 (8 项)
11. ☐ Brooks 3 theses
12. ☐ Subsumption 5 advantages + 5 limitations
13. ☐ Mars Explorer 5 rules（priority order）
14. ☐ Horizontal m^n vs Vertical m²(n-1)
15. ☐ 5 environment properties + chess/taxi
16. ☐ AGENT0 4 components + 3 message types
17. ☐ 6 rationality axioms
18. ☐ BDI 4 functions（brf/options/filter/plan）+ 6-step control loop

**目标：** 60min 内全部过完。每项 ≤ 3min。错的当场补，5min 后再考。

---

## §5 — 考试现场战术 (17:00-19:00)

### 进场前 (16:30-17:00)
- 早到 Hall A-Foyer，找 **Seat 6**（绿色高亮）
- ID 卡放桌上、笔×2、计算器
- 不再看任何资料 — 看了反而焦虑

### 17:00 开题 — 头 5 分钟
- **不动笔**。把 4 题全部读一遍，每题在脑子里标记：
  - "送分题" (named list / definition) → 先做
  - "计算题" (Shapley / MDP / voting) → 中间做
  - "essay 题" (BDI / Subsumption) → 最后做（写多写少都给分）

### 时间分配
- **每题严格 25-28 分钟**（4 题 × 28min = 112min < 120min，留 8min 余量）
- 看到一题卡住 5 分钟没头绪 → **跳**。回来再说。

### 写题原则
| 题型 | 写法 |
|------|------|
| **Named list** | 直接 bullet point，每条 1 行说明，不要写段落。**正确的 list = 满分**。 |
| **Computation** | **每一步都写出来**。Shapley 把所有 marginal contribution 都列出；MDP 把每个 V/Q 算式写出。final 答案错了，setup 对也能拿 70%。 |
| **Compare/contrast** | 表格优先。两列 + 4-5 行就够。 |
| **Essay** | 段落开头 = 定义；中间 = 3-5 个 bullet；结尾 = 1 句 takeaway。**不要写散文**。 |

### Sanity checks（每题写完检查）
- Shapley: Σ φᵢ = v(N) ✓
- Bayes: 概率和 = 1 ✓
- Bellman: 单位 / 符号 / γ 范围 ✓
- Voting: 总票数对得上 ✓

### 最后 10 分钟
- 不要写新内容，**回头检查算术**
- 哪题没写完 → 至少把 setup + 1-2 个关键 bullet 写上去（partial credit）

---

## §6 — 必须立刻知道的 3 件事

1. **如果某个我没列的话题出现在题目里**，你的 fallback 答案：
   - 看到 chance node / decision node / utility node → Module 3 decision network
   - 看到 lottery + utility → Module 3 utility theory
   - 看到 task announcement / bidding → Module 7 Contract Net
   - 看到 layered architecture → Module 4 horizontal vs vertical
   - 看到 LLM + tool / planning → Module 9 AI Agent 4 components
   - 看到 PPO / GRPO / RL → **跳**（明确不考）
2. **过去试卷我没拿到**，你**现在没时间登录 NTU library** 找了。直接跳过这步。
3. **饭一定要吃**。低血糖 → 算 MDP 算成翔。

---

## §7 — 你现在应该做的

**关掉这份文档，打开 `02-review-intel.md` 翻到 §2.2 Shapley value，开始背公式。**

10:15 现在。Block 1 计时开始。

---

## §8 — 紧急情况

- **15:00 之前发现某个 Tier 1 完全不会** → 跳掉那题的细节，只背 named list 部分（至少能写定义 + 列表 = 50% 分）。
- **疲劳爆表/想睡** → 设 20min 闹钟，trump 一下，然后继续。**不要超过 30min**。
- **焦虑到学不进去** → 出去走 5 分钟，回来强制写 1 道 drill 题（不读题，写解题步骤）。
- **早上 10:15 之后才看到这个 plan** → 见 §9 时间补救表。

## §9 — 如果你比这个 plan 起步更晚

| 现在时间 | 应当压缩做法 |
|---------|------------|
| 10:30-11:30 | 跟 §2 Block 1，但 Voting 部分压到 15min |
| 11:30-12:30 | 跳过 PD matrix 细节（只背最后答案），其余照做 |
| 12:30-13:30 | Block 1 + Block 2 合并：只做 Shapley + Subsumption + Contract Net + AI Agent 4 这 4 个最高 ROI 项 |
| 13:30-15:00 | **只做 §3 全量 memorization 清单的 18 项**，跳过所有计算题深做 |
| 15:00 之后 | 不再吸收新内容，只复述 named lists + 准备出门 |

---

End. 加油，明天就解放。
