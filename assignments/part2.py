"""
SC4003 Assignment 1 - Part 2: Complex Maze Environment Analysis

This module explores how environment complexity affects MDP convergence by:
  1. A 10x10 maze with wormhole (teleportation) mechanics
  2. Scaling experiments: grid size vs. convergence
  3. Discount factor sensitivity analysis

Key finding: Wormholes create non-local transitions that alter optimal policies
in interesting ways — the agent learns to seek wormhole entries when they provide
shortcuts to high-reward regions.

Usage:
    python part2.py

Output:
    All plots saved to ./output/
"""

import time

from maze_env import (
    create_wormhole_env, create_scaled_maze, create_part1_env,
    MazeEnvironment, ACTION_NAMES,
)
from algorithms import value_iteration, policy_iteration
from visualization import (
    plot_policy_and_utilities,
    plot_utility_convergence,
    plot_utility_heatmap,
    create_convergence_animation,
    plot_scaling_comparison,
    plot_discount_comparison,
)


def print_policy_grid(env: MazeEnvironment, policy: dict, label: str) -> None:
    """Print the policy as a grid of action names."""
    print(f"\n  {label} — Optimal Policy Grid:")
    for r in range(env.rows):
        row_str = "  "
        for c in range(env.cols):
            if env.grid[r][c] == "W":
                row_str += " WALL  "
            else:
                row_str += f" {ACTION_NAMES[policy[(r, c)]]:<6}"
        print(row_str)


def experiment_wormhole_maze() -> None:
    """
    Experiment 1: Wormhole Maze
    A 10x10 maze with bidirectional wormholes that teleport the agent.
    Wormholes are valid MDP transitions — they simply define non-local
    entries in the transition function T(s, a, s').
    """
    print("=" * 60)
    print("Experiment 1: Wormhole Maze (10x10)")
    print("=" * 60)

    env = create_wormhole_env(discount=0.99)
    print(f"Environment: {env.get_name()}")
    print(f"Wormholes: {env.wormholes}")
    print()

    # Value Iteration
    print("Running Value Iteration on wormhole maze...")
    vi_util, vi_pol, vi_hist = value_iteration(env)
    print_policy_grid(env, vi_pol, "Value Iteration (Wormhole)")

    plot_policy_and_utilities(
        env, vi_util, vi_pol,
        title="Part 2 — Wormhole Maze: Value Iteration Policy",
        filename="part2_wormhole_vi_policy",
    )
    plot_utility_heatmap(
        env, vi_util,
        title="Part 2 — Wormhole Maze: Utility Heatmap (VI)",
        filename="part2_wormhole_vi_heatmap",
    )
    plot_utility_convergence(
        env, vi_hist,
        title="Part 2 — Wormhole Maze: VI Convergence",
        filename="part2_wormhole_vi_convergence",
        sample_states=10,
    )
    create_convergence_animation(
        env, vi_hist,
        title="Wormhole Maze — VI Convergence",
        filename="part2_wormhole_vi_animation",
    )

    # Policy Iteration
    print("\nRunning Policy Iteration on wormhole maze...")
    pi_util, pi_pol, pi_hist = policy_iteration(env)

    plot_policy_and_utilities(
        env, pi_util, pi_pol,
        title="Part 2 — Wormhole Maze: Policy Iteration Policy",
        filename="part2_wormhole_pi_policy",
    )
    plot_utility_convergence(
        env, pi_hist,
        title="Part 2 — Wormhole Maze: PI Convergence",
        filename="part2_wormhole_pi_convergence",
        sample_states=10,
    )

    # Compare with and without wormholes
    print("\n--- Wormhole Impact Analysis ---")
    env_no_wh = MazeEnvironment(
        grid=env.grid, discount=0.99, wormholes={},
    )
    print("Running VI on same maze WITHOUT wormholes...")
    vi_util_no, vi_pol_no, vi_hist_no = value_iteration(env_no_wh)

    # Show how wormholes change policies at key locations
    wh_entries = list(env.wormholes.keys())
    print("\n  Policy differences at wormhole-adjacent states:")
    for state in env.states:
        if vi_pol[state] != vi_pol_no.get(state):
            print(f"    State {state}: "
                  f"with_wormhole={ACTION_NAMES[vi_pol[state]]}, "
                  f"without={ACTION_NAMES[vi_pol_no[state]]}")

    # Count total policy differences
    diffs = sum(1 for s in env.states if vi_pol[s] != vi_pol_no.get(s))
    print(f"\n  Total states with different policies: {diffs}/{env.num_states}")

    print(f"\n  VI iterations (with wormholes):    {len(vi_hist)-1}")
    print(f"  VI iterations (without wormholes): {len(vi_hist_no)-1}")


def experiment_scaling() -> None:
    """
    Experiment 2: Scaling Analysis
    How does grid size affect convergence speed for VI and PI?
    Tests grids from 6x6 to 50x50.
    """
    print("\n" + "=" * 60)
    print("Experiment 2: Scaling Analysis")
    print("=" * 60)

    sizes = [6, 8, 10, 15, 20, 30, 50]
    vi_iters, pi_iters = [], []
    vi_times, pi_times = [], []

    for size in sizes:
        env = create_scaled_maze(size=size, wall_density=0.15, seed=42, discount=0.99)
        print(f"\n  Grid {size}x{size} ({env.num_states} non-wall states):")

        # Value Iteration
        t0 = time.time()
        _, _, vi_hist = value_iteration(env)
        vi_t = time.time() - t0
        vi_iters.append(len(vi_hist) - 1)
        vi_times.append(vi_t)

        # Policy Iteration
        t0 = time.time()
        _, _, pi_hist = policy_iteration(env)
        pi_t = time.time() - t0
        pi_iters.append(len(pi_hist) - 1)
        pi_times.append(pi_t)

        print(f"    VI: {vi_iters[-1]} iters, {vi_t:.3f}s | "
              f"PI: {pi_iters[-1]} iters, {pi_t:.3f}s")

    plot_scaling_comparison(
        sizes, vi_iters, pi_iters, vi_times, pi_times,
        title="Part 2 — Convergence vs. Environment Size",
        filename="part2_scaling",
    )


def experiment_discount() -> None:
    """
    Experiment 3: Discount Factor Sensitivity
    How does gamma affect convergence speed?
    """
    print("\n" + "=" * 60)
    print("Experiment 3: Discount Factor Sensitivity")
    print("=" * 60)

    discounts = [0.1, 0.5, 0.8, 0.9, 0.95, 0.99, 0.999]
    vi_iters, pi_iters = [], []

    for gamma in discounts:
        env = create_part1_env(discount=gamma)
        print(f"\n  gamma = {gamma}:")

        _, _, vi_hist = value_iteration(env)
        _, _, pi_hist = policy_iteration(env)

        vi_iters.append(len(vi_hist) - 1)
        pi_iters.append(len(pi_hist) - 1)

        print(f"    VI: {vi_iters[-1]} iters | PI: {pi_iters[-1]} iters")

    plot_discount_comparison(
        discounts, vi_iters, pi_iters,
        filename="part2_discount",
    )


def main():
    print("=" * 60)
    print("SC4003 Assignment 1 — Part 2: Complex Environment Analysis")
    print("=" * 60)
    print()

    experiment_wormhole_maze()
    experiment_scaling()
    experiment_discount()

    print("\n" + "=" * 60)
    print("All Part 2 experiments complete. Plots saved to ./output/")
    print("=" * 60)


if __name__ == "__main__":
    main()
