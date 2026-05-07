"""
SC4003 Assignment 1 - MDP Solving Algorithms
Implements Value Iteration and Policy Iteration for grid-world MDPs.

Reference: Russell & Norvig, "Artificial Intelligence: A Modern Approach",
           Chapters 16-17 (3rd edition, 2010).
"""

import numpy as np
from maze_env import MazeEnvironment, ACTIONS, UP


def bellman_update(
    env: MazeEnvironment, utilities: dict[tuple, float], state: tuple, action: int
) -> float:
    """
    Compute the expected utility of taking a given action from a given state,
    using the Bellman equation:
        Q(s, a) = sum_s' T(s, a, s') * [R(s') + gamma * U(s')]

    This is the core building block for both value iteration and policy iteration.
    """
    expected = 0.0
    for next_state, prob in env.get_transition_probs(state[0], state[1], action):
        r_next = env.reward(next_state[0], next_state[1])
        expected += prob * (r_next + env.discount * utilities[next_state])
    return expected


# ============================================================
# Value Iteration (Section 17.2 in AIMA)
# ============================================================

def value_iteration(
    env: MazeEnvironment,
    epsilon: float = 1e-6,
    max_iter: int = 10000,
) -> tuple[dict[tuple, float], dict[tuple, int], list[dict[tuple, float]]]:
    """
    Value Iteration algorithm.

    Repeatedly updates the utility of each state using the Bellman optimality
    equation until the maximum change in any state's utility falls below the
    convergence threshold: epsilon * (1 - gamma) / gamma.

    Args:
        env: The maze environment (MDP).
        epsilon: Convergence threshold parameter.
        max_iter: Maximum number of iterations.

    Returns:
        utilities: Final utility values for all non-wall states.
        policy: Optimal action for each non-wall state.
        history: List of utility snapshots at each iteration (for plotting).
    """
    # Initialize all utilities to zero
    utilities: dict[tuple, float] = {s: 0.0 for s in env.states}
    history: list[dict[tuple, float]] = [utilities.copy()]

    # Convergence threshold from AIMA Eq. 17.8
    threshold = epsilon * (1 - env.discount) / env.discount

    for iteration in range(1, max_iter + 1):
        new_utilities: dict[tuple, float] = {}
        max_delta = 0.0

        for state in env.states:
            # For each state, find the action that maximizes expected utility
            best_value = max(
                bellman_update(env, utilities, state, a) for a in ACTIONS
            )
            new_utilities[state] = best_value
            max_delta = max(max_delta, abs(new_utilities[state] - utilities[state]))

        utilities = new_utilities
        history.append(utilities.copy())

        if max_delta < threshold:
            print(f"  Value Iteration converged after {iteration} iterations "
                  f"(max delta = {max_delta:.2e})")
            break
    else:
        print(f"  Value Iteration reached max iterations ({max_iter})")

    # Extract optimal policy from final utilities
    policy = extract_policy(env, utilities)

    return utilities, policy, history


# ============================================================
# Policy Iteration (Section 17.3 in AIMA)
# ============================================================

def policy_iteration(
    env: MazeEnvironment,
    max_iter: int = 10000,
    eval_max_iter: int = 500,
    eval_epsilon: float = 1e-6,
) -> tuple[dict[tuple, float], dict[tuple, int], list[dict[tuple, float]]]:
    """
    Policy Iteration algorithm.

    Alternates between two steps:
    1. Policy Evaluation: compute utilities for the current policy.
    2. Policy Improvement: update the policy greedily based on utilities.

    Terminates when the policy no longer changes (guaranteed to converge
    in a finite number of steps for finite MDPs).

    Args:
        env: The maze environment (MDP).
        max_iter: Maximum number of policy improvement steps.
        eval_max_iter: Maximum iterations for each policy evaluation phase.
        eval_epsilon: Convergence threshold for policy evaluation.

    Returns:
        utilities: Final utility values for all non-wall states.
        policy: Optimal action for each non-wall state.
        history: List of utility snapshots at each policy evaluation step.
    """
    # Initialize with a uniform policy (all UP)
    policy: dict[tuple, int] = {s: UP for s in env.states}
    utilities: dict[tuple, float] = {s: 0.0 for s in env.states}
    history: list[dict[tuple, float]] = [utilities.copy()]

    for iteration in range(1, max_iter + 1):
        # Step 1: Policy Evaluation
        # Solve for utilities under the current fixed policy
        utilities = _policy_evaluation(
            env, policy, utilities, eval_max_iter, eval_epsilon
        )
        history.append(utilities.copy())

        # Step 2: Policy Improvement
        # Check each state: is there a better action than the current policy?
        changed = False
        for state in env.states:
            current_value = bellman_update(env, utilities, state, policy[state])
            best_action = policy[state]
            best_value = current_value

            for action in ACTIONS:
                action_value = bellman_update(env, utilities, state, action)
                if action_value > best_value:
                    best_value = action_value
                    best_action = action

            if best_action != policy[state]:
                policy[state] = best_action
                changed = True

        if not changed:
            print(f"  Policy Iteration converged after {iteration} iterations")
            break
    else:
        print(f"  Policy Iteration reached max iterations ({max_iter})")

    return utilities, policy, history


def _policy_evaluation(
    env: MazeEnvironment,
    policy: dict[tuple, int],
    utilities: dict[tuple, float],
    max_iter: int,
    epsilon: float,
) -> dict[tuple, float]:
    """
    Iterative policy evaluation: compute U^pi(s) for a fixed policy pi.
    Uses simplified Bellman update (no max over actions, just the policy action).
    """
    for _ in range(max_iter):
        new_utilities: dict[tuple, float] = {}
        max_delta = 0.0

        for state in env.states:
            new_utilities[state] = bellman_update(
                env, utilities, state, policy[state]
            )
            max_delta = max(max_delta, abs(new_utilities[state] - utilities[state]))

        utilities = new_utilities

        if max_delta < epsilon:
            break

    return utilities


# ============================================================
# Utility functions
# ============================================================

def extract_policy(
    env: MazeEnvironment, utilities: dict[tuple, float]
) -> dict[tuple, int]:
    """Extract the greedy policy from a set of utility values."""
    policy: dict[tuple, int] = {}
    for state in env.states:
        best_action = max(
            ACTIONS, key=lambda a: bellman_update(env, utilities, state, a)
        )
        policy[state] = best_action
    return policy
