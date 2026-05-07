"""
Generate the PDF report for SC4003 Assignment 1.
Run after part1.py and part2.py have produced all output plots.
"""

from fpdf import FPDF
from pathlib import Path

OUTPUT_DIR = Path("output")
REPORT_NAME = "student_.pdf"


class Report(FPDF):
    def header(self):
        if self.page_no() > 1:
            self.set_font("Helvetica", "I", 8)
            self.cell(0, 5, "SC4003 Assignment 1 - Agent Decision Making", align="C")
            self.ln(8)

    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "I", 8)
        self.cell(0, 10, f"Page {self.page_no()}/{{nb}}", align="C")

    def section_title(self, title: str):
        self.set_font("Helvetica", "B", 14)
        self.set_fill_color(230, 230, 230)
        self.cell(0, 10, title, fill=True, new_x="LMARGIN", new_y="NEXT")
        self.ln(3)

    def subsection_title(self, title: str):
        self.set_font("Helvetica", "B", 11)
        self.cell(0, 8, title, new_x="LMARGIN", new_y="NEXT")
        self.ln(1)

    def body_text(self, text: str):
        self.set_font("Helvetica", "", 10)
        self.multi_cell(0, 5, text)
        self.ln(2)

    def add_image_centered(self, path: str, w: int = 160):
        x = (self.w - w) / 2
        self.image(path, x=x, w=w)
        self.ln(5)

    def add_utility_table(self, data: list[tuple[str, str, str]]):
        self.set_font("Courier", "B", 8)
        col_w = [30, 25, 35]
        headers = ["State", "Cell Type", "Utility"]
        for i, h in enumerate(headers):
            self.cell(col_w[i], 6, h, border=1, align="C")
        self.ln()
        self.set_font("Courier", "", 8)
        for row in data:
            for i, val in enumerate(row):
                self.cell(col_w[i], 5, val, border=1, align="C")
            self.ln()
        self.ln(3)


def build_report():
    pdf = Report()
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=20)

    # ============================================================
    # Title Page
    # ============================================================
    pdf.add_page()
    pdf.ln(40)
    pdf.set_font("Helvetica", "B", 24)
    pdf.cell(0, 15, "SC4003 CE/CZ4046", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 15, "Intelligent Agents", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(10)
    pdf.set_font("Helvetica", "", 18)
    pdf.cell(0, 12, "Assignment 1: Agent Decision Making", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(30)
    pdf.set_font("Helvetica", "", 12)
    pdf.cell(0, 8, "Student", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 8, "Matriculation: ", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(10)
    pdf.cell(0, 8, "School of Computer Science and Engineering", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 8, "Nanyang Technological University", align="C", new_x="LMARGIN", new_y="NEXT")

    # ============================================================
    # Part 1: Value Iteration
    # ============================================================
    pdf.add_page()
    pdf.section_title("Part 1: Value Iteration")

    pdf.subsection_title("1.1 Description of Implemented Solution")
    pdf.body_text(
        "Value Iteration (VI) is based on the Bellman optimality equation. The algorithm "
        "iteratively updates the utility of each state by computing the maximum expected "
        "utility over all possible actions:\n\n"
        "    U(s) <- max_a sum_s' T(s,a,s') * [R(s') + gamma * U(s')]\n\n"
        "where T(s,a,s') is the transition probability, R(s') is the reward at the next "
        "state, and gamma is the discount factor (0.99)."
    )
    pdf.body_text(
        "The transition model is stochastic: the intended action succeeds with probability "
        "0.8, and with probability 0.1 each, the agent moves perpendicular to the intended "
        "direction. If a move would hit a wall or go out of bounds, the agent stays in place."
    )
    pdf.body_text(
        "Convergence is determined by the AIMA threshold: epsilon * (1 - gamma) / gamma, "
        "where epsilon = 1e-6. All utilities are initialized to zero. Since there are no "
        "terminal states, the agent's state sequence is infinite, and the discount factor "
        "ensures that utility values converge to finite values."
    )
    pdf.body_text(
        "Value Iteration converged after 1833 iterations. The high iteration count is "
        "expected for gamma = 0.99, as utilities converge slowly when the discount factor "
        "is close to 1 (the effective horizon is approximately 1/(1-gamma) = 100 steps)."
    )

    pdf.subsection_title("1.2 Optimal Policy (Value Iteration)")
    pdf.body_text(
        "The figure below shows the optimal policy (arrows indicating the best action "
        "at each state) overlaid with utility values. Green cells (+1 reward) have the "
        "highest utilities, and the policy generally directs the agent toward the green "
        "cell at (0,0) which has the highest utility of 100.0 due to its +1 reward and "
        "proximity to other high-reward cells."
    )
    pdf.add_image_centered(str(OUTPUT_DIR / "part1_vi_policy.png"), w=155)

    pdf.subsection_title("1.3 Utilities of All States (Value Iteration)")
    pdf.body_text(
        "The utility heatmap provides a visual overview. The green cell at (0,0) has the "
        "highest utility (~100.0), while bottom-row cells have lower utilities (~85-90) "
        "due to their distance from high-reward regions and the wall barrier at row 4."
    )
    pdf.add_image_centered(str(OUTPUT_DIR / "part1_vi_heatmap.png"), w=140)

    # Utility table
    pdf.body_text("Complete utility values for all 31 non-wall states:")
    vi_utilities = [
        ("(0,0)", "G (+1)", "100.0000"), ("(0,2)", "G (+1)", "94.9586"),
        ("(0,3)", "White", "94.8254"), ("(0,4)", "White", "93.5807"),
        ("(0,5)", "G (+1)", "93.2063"), ("(1,0)", "White", "99.4248"),
        ("(1,1)", "B (-1)", "97.8461"), ("(1,2)", "White", "95.5100"),
        ("(1,3)", "G (+1)", "94.2979"), ("(1,5)", "B (-1)", "92.7923"),
        ("(2,0)", "White", "97.9516"), ("(2,1)", "White", "96.5646"),
        ("(2,2)", "B (-1)", "95.1004"), ("(2,3)", "White", "94.1037"),
        ("(2,4)", "G (+1)", "92.9785"), ("(2,5)", "White", "92.7089"),
        ("(3,0)", "White", "96.5293"), ("(3,1)", "Start", "95.4063"),
        ("(3,2)", "B (-1)", "94.0474"), ("(3,3)", "White", "92.8843"),
        ("(3,4)", "White", "92.8130"), ("(3,5)", "G (+1)", "91.7524"),
        ("(4,3)", "B (-1)", "91.5395"), ("(4,4)", "White", "91.4920"),
        ("(4,5)", "White", "91.5823"), ("(5,0)", "White", "85.8630"),
        ("(5,1)", "White", "87.0102"), ("(5,2)", "White", "88.1720"),
        ("(5,3)", "White", "89.3484"), ("(5,4)", "White", "90.2026"),
        ("(5,5)", "White", "90.3587"),
    ]
    pdf.add_utility_table(vi_utilities)

    pdf.subsection_title("1.4 Utility Convergence Plot (Value Iteration)")
    pdf.body_text(
        "The figure below shows utility estimates as a function of the number of iterations, "
        "analogous to Figure 17.5(a) in AIMA. Each line represents a different state. "
        "Initially, all utilities are zero. They rise rapidly in the first ~200 iterations "
        "and then gradually converge to their final values. States closer to green cells "
        "converge to higher utility values."
    )
    pdf.add_image_centered(str(OUTPUT_DIR / "part1_vi_convergence.png"), w=160)

    # ============================================================
    # Part 1: Policy Iteration
    # ============================================================
    pdf.add_page()
    pdf.section_title("Part 1: Policy Iteration")

    pdf.subsection_title("1.5 Description of Implemented Solution")
    pdf.body_text(
        "Policy Iteration (PI) alternates between two phases:\n\n"
        "1. Policy Evaluation: Given a fixed policy pi, compute the utility of each state "
        "by solving U^pi(s) = sum_s' T(s, pi(s), s') * [R(s') + gamma * U^pi(s')]. "
        "This is done iteratively until convergence (epsilon = 1e-6).\n\n"
        "2. Policy Improvement: For each state, check if any action yields a higher "
        "expected utility than the current policy action. If so, update the policy."
    )
    pdf.body_text(
        "The algorithm terminates when the policy no longer changes (stable policy). "
        "The initial policy assigns action UP to all states."
    )
    pdf.body_text(
        "Policy Iteration converged after only 5 iterations (policy improvement steps). "
        "Each iteration involves a full policy evaluation, but the total number of "
        "outer iterations is dramatically fewer than Value Iteration (5 vs 1833). "
        "This is because PI directly solves for exact utilities under a fixed policy, "
        "while VI must propagate utility updates one step at a time."
    )

    pdf.subsection_title("1.6 Optimal Policy (Policy Iteration)")
    pdf.body_text(
        "The optimal policy found by Policy Iteration is identical to that found by "
        "Value Iteration, confirming the correctness of both implementations."
    )
    pdf.add_image_centered(str(OUTPUT_DIR / "part1_pi_policy.png"), w=155)

    pdf.subsection_title("1.7 Utilities of All States (Policy Iteration)")
    pdf.body_text(
        "The utility values from Policy Iteration match those from Value Iteration "
        "with a maximum difference of 5.90e-05, well within numerical tolerance."
    )
    pdf.add_image_centered(str(OUTPUT_DIR / "part1_pi_heatmap.png"), w=140)

    pi_utilities = [
        ("(0,0)", "G (+1)", "99.9999"), ("(0,2)", "G (+1)", "94.9585"),
        ("(0,3)", "White", "94.8254"), ("(0,4)", "White", "93.5806"),
        ("(0,5)", "G (+1)", "93.2063"), ("(1,0)", "White", "99.4248"),
        ("(1,1)", "B (-1)", "97.8461"), ("(1,2)", "White", "95.5099"),
        ("(1,3)", "G (+1)", "94.2978"), ("(1,5)", "B (-1)", "92.7922"),
        ("(2,0)", "White", "97.9515"), ("(2,1)", "White", "96.5646"),
        ("(2,2)", "B (-1)", "95.1003"), ("(2,3)", "White", "94.1037"),
        ("(2,4)", "G (+1)", "92.9785"), ("(2,5)", "White", "92.7089"),
        ("(3,0)", "White", "96.5292"), ("(3,1)", "Start", "95.4062"),
        ("(3,2)", "B (-1)", "94.0474"), ("(3,3)", "White", "92.8843"),
        ("(3,4)", "White", "92.8130"), ("(3,5)", "G (+1)", "91.7524"),
        ("(4,3)", "B (-1)", "91.5395"), ("(4,4)", "White", "91.4919"),
        ("(4,5)", "White", "91.5822"), ("(5,0)", "White", "85.8629"),
        ("(5,1)", "White", "87.0102"), ("(5,2)", "White", "88.1719"),
        ("(5,3)", "White", "89.3483"), ("(5,4)", "White", "90.2026"),
        ("(5,5)", "White", "90.3587"),
    ]
    pdf.add_utility_table(pi_utilities)

    pdf.subsection_title("1.8 Utility Convergence Plot (Policy Iteration)")
    pdf.body_text(
        "The convergence plot for Policy Iteration shows a very different pattern from "
        "Value Iteration. Since PI converges in only 5 outer iterations, each recorded "
        "snapshot represents a full policy evaluation cycle. The utilities jump to near-"
        "optimal values much more quickly."
    )
    pdf.add_image_centered(str(OUTPUT_DIR / "part1_pi_convergence.png"), w=160)

    # ============================================================
    # Part 1: Comparison
    # ============================================================
    pdf.subsection_title("1.9 Comparison: VI vs PI")
    pdf.body_text(
        "Both algorithms converge to the same optimal policy and nearly identical "
        "utility values (max difference: 5.90e-05).\n\n"
        "Key differences:\n"
        "- Value Iteration: 1833 iterations to converge. Each iteration is cheap "
        "(one Bellman update per state), but many iterations are needed.\n"
        "- Policy Iteration: 5 iterations to converge. Each iteration is more expensive "
        "(requires solving a linear system via iterative policy evaluation), but very "
        "few outer iterations are needed.\n\n"
        "In practice, Policy Iteration is often faster for small-to-medium MDPs because "
        "the policy stabilizes quickly even though each evaluation step is more expensive."
    )

    # ============================================================
    # Part 2: Complex Environment
    # ============================================================
    pdf.add_page()
    pdf.section_title("Part 2: Complex Maze Environment Analysis")

    pdf.subsection_title("2.1 Wormhole Maze (10x10)")
    pdf.body_text(
        "To explore how environment complexity affects MDP convergence, we designed a "
        "10x10 maze with bidirectional wormholes (teleportation mechanics). Wormholes "
        "create non-local transitions in the state space: when an agent steps onto a "
        "wormhole entry cell, it is instantly teleported to the corresponding exit cell.\n\n"
        "This is a valid MDP extension because wormholes are simply deterministic entries "
        "in the transition function T(s,a,s'). The Markov property is preserved since "
        "the teleportation depends only on the current state, not on history.\n\n"
        "The maze has 83 non-wall states and two wormhole pairs:\n"
        "  - Wormhole A: (9,0) <-> (0,8) (bottom-left to top-right)\n"
        "  - Wormhole B: (5,0) <-> (4,9) (mid-left to mid-right)"
    )
    pdf.add_image_centered(str(OUTPUT_DIR / "part2_wormhole_vi_policy.png"), w=155)
    pdf.add_image_centered(str(OUTPUT_DIR / "part2_wormhole_vi_heatmap.png"), w=140)

    pdf.subsection_title("2.2 Wormhole Impact Analysis")
    pdf.body_text(
        "To quantify the impact of wormholes, we compared the optimal policies with "
        "and without wormholes on the same maze layout.\n\n"
        "Results:\n"
        "- 29 out of 83 states (35%) have different optimal policies when wormholes are "
        "present. This demonstrates that wormholes significantly alter the agent's "
        "strategy.\n"
        "- Many states near wormhole entries change their policy to direct the agent "
        "toward the wormhole, effectively creating shortcuts through the maze.\n"
        "- The number of VI iterations remains the same (1821) because convergence speed "
        "depends primarily on the discount factor, not on the transition structure."
    )

    pdf.subsection_title("2.3 Convergence vs Environment Size (Scaling Analysis)")
    pdf.body_text(
        "We tested grids from 6x6 to 50x50 (32 to 2119 non-wall states) to study "
        "how environment size affects convergence."
    )
    pdf.add_image_centered(str(OUTPUT_DIR / "part2_scaling.png"), w=165)
    pdf.body_text(
        "Key findings:\n\n"
        "1. VI iteration count is nearly constant (~1800-1833) across all grid sizes. "
        "This is because the convergence threshold depends on the discount factor "
        "(epsilon * (1-gamma)/gamma), not on the number of states. With gamma=0.99, "
        "approximately 1833 iterations are always needed regardless of maze size.\n\n"
        "2. PI iteration count grows slowly (7 to 14 iterations from 6x6 to 50x50). "
        "Policy Iteration scales much better in terms of iteration count because each "
        "iteration performs exact policy evaluation.\n\n"
        "3. Wall-clock time scales roughly quadratically with grid size for both methods, "
        "since each iteration must process all states, and the number of states grows "
        "as O(N^2) for an NxN grid.\n\n"
        "4. Both VI and PI successfully learn correct policies on all tested sizes "
        "(up to 50x50 with 2119 states), demonstrating that the algorithms can handle "
        "environments of significant complexity."
    )

    pdf.subsection_title("2.4 Discount Factor Sensitivity")
    pdf.body_text(
        "We tested how the discount factor gamma affects convergence speed on the "
        "Part 1 maze (6x6)."
    )
    pdf.add_image_centered(str(OUTPUT_DIR / "part2_discount.png"), w=150)
    pdf.body_text(
        "Key findings:\n\n"
        "1. VI iterations increase dramatically as gamma approaches 1:\n"
        "   gamma=0.1: 7 iters, gamma=0.5: 21, gamma=0.9: 153, gamma=0.99: 1833, "
        "gamma=0.999: 10000 (max limit reached).\n"
        "   This is because the convergence threshold is epsilon*(1-gamma)/gamma, which "
        "shrinks as gamma increases. Higher gamma means the agent cares about rewards "
        "further in the future, requiring more iterations to propagate utility values.\n\n"
        "2. PI iterations remain nearly constant (5-6) regardless of gamma. Policy "
        "Iteration is much less sensitive to the discount factor because it evaluates "
        "the policy exactly in each step. The policy stabilizes quickly even when "
        "utility values have not yet fully converged.\n\n"
        "3. For gamma=0.999, VI failed to converge within the 10000 iteration limit, "
        "while PI still converged in just 6 iterations. This highlights PI's advantage "
        "for problems requiring high discount factors."
    )

    pdf.subsection_title("2.5 How Complex Can the Environment Be?")
    pdf.body_text(
        "Our experiments demonstrate that both VI and PI can learn correct policies "
        "for environments of substantial complexity:\n\n"
        "- Grid sizes up to 50x50 (2119 states) converge successfully.\n"
        "- Non-local transitions (wormholes) are handled correctly without any "
        "algorithmic modifications.\n"
        "- The algorithms correctly learn to exploit wormhole shortcuts when beneficial.\n\n"
        "The main limiting factor is not algorithmic correctness but computational time: "
        "VI's per-iteration cost scales linearly with the number of states, and PI's "
        "policy evaluation step scales quadratically (matrix operations). For very large "
        "state spaces (e.g., thousands of states), PI becomes the preferred algorithm "
        "due to its dramatically lower iteration count.\n\n"
        "In theory, both algorithms are guaranteed to converge for any finite MDP with "
        "a discount factor gamma < 1, regardless of the complexity of the transition "
        "structure (including wormholes, multiple reward types, and dense wall patterns)."
    )

    # Save
    pdf.output(REPORT_NAME)
    print(f"Report saved: {REPORT_NAME}")


if __name__ == "__main__":
    build_report()
