"""
SC4003 Assignment 1 - Part 1: Agent Decision Making
Solves the given 6x6 maze environment using Value Iteration and Policy Iteration.

Usage:
    python part1.py

Output:
    - Optimal policy plots (arrows + utility values)
    - Utility convergence curves (similar to AIMA Figure 17.5a)
    - Animated convergence GIF
    All saved to ./output/
"""

from maze_env import create_part1_env, ACTION_NAMES
from algorithms import value_iteration, policy_iteration
from visualization import (
    plot_policy_and_utilities,
    plot_utility_convergence,
    plot_utility_heatmap,
    create_convergence_animation,
)


def print_utilities_table(env, utilities, label: str) -> None:
    """Print a formatted table of all state utilities."""
    print(f"\n  {label} — Utilities of All States:")
    print(f"  {'State':<12} {'Cell Type':<12} {'Utility':>10}")
    print(f"  {'-'*34}")
    for state in sorted(env.states):
        cell = env.grid[state[0]][state[1]]
        print(f"  ({state[0]},{state[1]})       {cell:<12} {utilities[state]:>10.4f}")


def print_policy_grid(env, policy, label: str) -> None:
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


def main():
    print("=" * 60)
    print("SC4003 Assignment 1 — Part 1: Agent Decision Making")
    print("=" * 60)

    # Create the assignment maze environment
    env = create_part1_env(discount=0.99)
    print(f"\nEnvironment: {env.get_name()}")
    print(f"Discount factor: {env.discount}")
    print(f"Transition model: p_intended=0.8, p_sidestep=0.1")
    print(f"Rewards: green=+1, brown=-1, white=-0.05")
    print(f"No terminal states (infinite horizon)\n")

    # --------------------------------------------------------
    # Value Iteration
    # --------------------------------------------------------
    print("-" * 60)
    print("Running Value Iteration...")
    vi_utilities, vi_policy, vi_history = value_iteration(env)

    print_utilities_table(env, vi_utilities, "Value Iteration")
    print_policy_grid(env, vi_policy, "Value Iteration")

    plot_policy_and_utilities(
        env, vi_utilities, vi_policy,
        title="Part 1 — Value Iteration: Optimal Policy & Utilities",
        filename="part1_vi_policy",
    )
    plot_utility_convergence(
        env, vi_history,
        title="Part 1 — Value Iteration: Utility Convergence",
        filename="part1_vi_convergence",
    )
    plot_utility_heatmap(
        env, vi_utilities,
        title="Part 1 — Value Iteration: Utility Heatmap",
        filename="part1_vi_heatmap",
    )
    create_convergence_animation(
        env, vi_history,
        title="Value Iteration Convergence",
        filename="part1_vi_animation",
    )

    # --------------------------------------------------------
    # Policy Iteration
    # --------------------------------------------------------
    print("\n" + "-" * 60)
    print("Running Policy Iteration...")
    pi_utilities, pi_policy, pi_history = policy_iteration(env)

    print_utilities_table(env, pi_utilities, "Policy Iteration")
    print_policy_grid(env, pi_policy, "Policy Iteration")

    plot_policy_and_utilities(
        env, pi_utilities, pi_policy,
        title="Part 1 — Policy Iteration: Optimal Policy & Utilities",
        filename="part1_pi_policy",
    )
    plot_utility_convergence(
        env, pi_history,
        title="Part 1 — Policy Iteration: Utility Convergence",
        filename="part1_pi_convergence",
    )
    plot_utility_heatmap(
        env, pi_utilities,
        title="Part 1 — Policy Iteration: Utility Heatmap",
        filename="part1_pi_heatmap",
    )
    create_convergence_animation(
        env, pi_history,
        title="Policy Iteration Convergence",
        filename="part1_pi_animation",
    )

    # --------------------------------------------------------
    # Comparison
    # --------------------------------------------------------
    print("\n" + "-" * 60)
    print("Comparison Summary:")
    print(f"  Value Iteration:  {len(vi_history)-1} iterations")
    print(f"  Policy Iteration: {len(pi_history)-1} iterations")

    # Verify both methods produce the same policy
    same_policy = all(vi_policy[s] == pi_policy[s] for s in env.states)
    print(f"  Same optimal policy: {same_policy}")

    max_util_diff = max(abs(vi_utilities[s] - pi_utilities[s]) for s in env.states)
    print(f"  Max utility difference: {max_util_diff:.2e}")

    print("\nAll plots saved to ./output/")
    print("=" * 60)


if __name__ == "__main__":
    main()
