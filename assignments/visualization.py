"""
SC4003 Assignment 1 - Visualization Module
Produces publication-quality plots of policies, utilities, and convergence curves.
Includes animated GIF generation for the convergence process.
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.colors as mcolors
from matplotlib.animation import FuncAnimation
from pathlib import Path

from maze_env import (
    MazeEnvironment, WALL, GREEN, BROWN, WHITE, START,
    ACTIONS, ACTION_SYMBOLS, ACTION_NAMES, UP, DOWN, LEFT, RIGHT,
)

# Output directory
OUTPUT_DIR = Path("output")
OUTPUT_DIR.mkdir(exist_ok=True)

# Color scheme
CELL_COLORS = {
    WALL: "#4a4a4a",
    GREEN: "#4CAF50",
    BROWN: "#E65100",
    WHITE: "#FAFAFA",
    START: "#BBDEFB",
}

# Arrow direction vectors for policy display (row_delta inverted for plot coords)
ARROW_DX = {UP: 0, DOWN: 0, LEFT: -0.3, RIGHT: 0.3}
ARROW_DY = {UP: 0.3, DOWN: -0.3, LEFT: 0, RIGHT: 0}


def plot_policy_and_utilities(
    env: MazeEnvironment,
    utilities: dict[tuple, float],
    policy: dict[tuple, int],
    title: str = "Optimal Policy & Utilities",
    filename: str = "policy",
) -> None:
    """
    Plot the maze grid with:
    - Cell background colors indicating tile type
    - Arrows showing the optimal policy direction
    - Numeric utility values in each cell
    - Wormhole indicators (if present)
    """
    fig, ax = plt.subplots(1, 1, figsize=(max(env.cols * 1.4, 8), max(env.rows * 1.4, 6)))

    for r in range(env.rows):
        for c in range(env.cols):
            cell = env.grid[r][c]
            color = CELL_COLORS.get(cell, CELL_COLORS[WHITE])

            # Draw cell background
            rect = mpatches.FancyBboxPatch(
                (c, env.rows - 1 - r), 1, 1,
                boxstyle="round,pad=0.02",
                facecolor=color, edgecolor="#999999", linewidth=0.8,
            )
            ax.add_patch(rect)

            if cell == WALL:
                ax.text(c + 0.5, env.rows - 0.5 - r, "WALL",
                        ha="center", va="center", fontsize=7, color="white",
                        fontweight="bold")
                continue

            state = (r, c)
            u = utilities[state]
            a = policy[state]

            # Draw policy arrow
            ax.annotate(
                "", xy=(c + 0.5 + ARROW_DX[a], env.rows - 0.5 - r + ARROW_DY[a]),
                xytext=(c + 0.5, env.rows - 0.5 - r),
                arrowprops=dict(arrowstyle="->", color="black", lw=1.8),
            )

            # Draw utility value
            ax.text(c + 0.5, env.rows - 0.85 - r, f"{u:.3f}",
                    ha="center", va="center", fontsize=6.5,
                    color="#333333", fontfamily="monospace")

            # Mark wormhole entries with a portal symbol
            if state in env.wormholes:
                target = env.wormholes[state]
                ax.text(c + 0.5, env.rows - 0.18 - r, f"\u26AB\u2192({target[0]},{target[1]})",
                        ha="center", va="center", fontsize=5, color="#7B1FA2")

    ax.set_xlim(0, env.cols)
    ax.set_ylim(0, env.rows)
    ax.set_aspect("equal")
    ax.set_xticks(range(env.cols))
    ax.set_yticks(range(env.rows))
    ax.set_xticklabels(range(env.cols))
    ax.set_yticklabels(range(env.rows - 1, -1, -1))
    ax.set_xlabel("Column")
    ax.set_ylabel("Row")
    ax.set_title(title, fontsize=13, fontweight="bold", pad=12)
    ax.grid(True, alpha=0.3)

    # Legend
    legend_elements = [
        mpatches.Patch(facecolor=CELL_COLORS[GREEN], label="Green (+1)"),
        mpatches.Patch(facecolor=CELL_COLORS[BROWN], label="Brown (-1)"),
        mpatches.Patch(facecolor=CELL_COLORS[WHITE], label="White (-0.05)"),
        mpatches.Patch(facecolor=CELL_COLORS[WALL], label="Wall"),
    ]
    if env.wormholes:
        legend_elements.append(
            mpatches.Patch(facecolor="#CE93D8", label="Wormhole")
        )
    ax.legend(handles=legend_elements, loc="upper left", bbox_to_anchor=(1.01, 1),
              fontsize=8)

    plt.tight_layout()
    fig.savefig(OUTPUT_DIR / f"{filename}.png", dpi=200, bbox_inches="tight")
    plt.close(fig)
    print(f"  Saved: {OUTPUT_DIR / filename}.png")


def plot_utility_convergence(
    env: MazeEnvironment,
    history: list[dict[tuple, float]],
    title: str = "Utility Convergence",
    filename: str = "convergence",
    sample_states: int = 8,
) -> None:
    """
    Plot utility estimates as a function of iteration number,
    similar to Figure 17.5(a) in AIMA.
    Shows a subset of states to keep the plot readable.
    """
    if not history:
        return

    # Select a diverse sample of states (corners, center, reward cells)
    all_states = env.states
    indices = np.linspace(0, len(all_states) - 1, min(sample_states, len(all_states)))
    selected_states = [all_states[int(i)] for i in indices]

    iterations = list(range(len(history)))

    fig, ax = plt.subplots(figsize=(10, 6))

    for state in selected_states:
        values = [h[state] for h in history]
        cell_type = env.grid[state[0]][state[1]]
        label = f"({state[0]},{state[1]}) [{cell_type}]"
        ax.plot(iterations, values, label=label, linewidth=1.2)

    ax.set_xlabel("Iteration", fontsize=11)
    ax.set_ylabel("Utility Estimate", fontsize=11)
    ax.set_title(title, fontsize=13, fontweight="bold")
    ax.legend(fontsize=8, loc="best", ncol=2)
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    fig.savefig(OUTPUT_DIR / f"{filename}.png", dpi=200, bbox_inches="tight")
    plt.close(fig)
    print(f"  Saved: {OUTPUT_DIR / filename}.png")


def plot_utility_heatmap(
    env: MazeEnvironment,
    utilities: dict[tuple, float],
    title: str = "Utility Heatmap",
    filename: str = "heatmap",
) -> None:
    """Plot a heatmap of utility values across the grid."""
    grid = np.full((env.rows, env.cols), np.nan)
    for state in env.states:
        grid[state[0]][state[1]] = utilities[state]

    fig, ax = plt.subplots(figsize=(max(env.cols * 1.0, 7), max(env.rows * 0.8, 5)))

    # Custom colormap: red (negative) -> white (zero) -> green (positive)
    cmap = mcolors.LinearSegmentedColormap.from_list(
        "utility", ["#E53935", "#FFECB3", "#43A047"]
    )
    cmap.set_bad(color="#4a4a4a")  # walls shown as dark gray

    im = ax.imshow(grid, cmap=cmap, interpolation="nearest", aspect="equal")

    # Annotate each cell with its utility value
    for r in range(env.rows):
        for c in range(env.cols):
            if not np.isnan(grid[r][c]):
                ax.text(c, r, f"{grid[r][c]:.2f}", ha="center", va="center",
                        fontsize=7, fontfamily="monospace",
                        color="black" if abs(grid[r][c]) < 5 else "white")
            else:
                ax.text(c, r, "W", ha="center", va="center",
                        fontsize=8, color="white", fontweight="bold")

    ax.set_xticks(range(env.cols))
    ax.set_yticks(range(env.rows))
    ax.set_xlabel("Column")
    ax.set_ylabel("Row")
    ax.set_title(title, fontsize=13, fontweight="bold")

    plt.colorbar(im, ax=ax, label="Utility", shrink=0.8)
    plt.tight_layout()
    fig.savefig(OUTPUT_DIR / f"{filename}.png", dpi=200, bbox_inches="tight")
    plt.close(fig)
    print(f"  Saved: {OUTPUT_DIR / filename}.png")


def create_convergence_animation(
    env: MazeEnvironment,
    history: list[dict[tuple, float]],
    title: str = "Value Iteration Convergence",
    filename: str = "convergence_anim",
    interval: int = 100,
    max_frames: int = 200,
) -> None:
    """
    Create an animated GIF showing the utility heatmap evolving over iterations.
    This visualization makes it easy to see how utilities propagate through the maze.
    """
    # Subsample frames if there are too many iterations
    total = len(history)
    if total > max_frames:
        step = total // max_frames
        frames = list(range(0, total, step))
        if frames[-1] != total - 1:
            frames.append(total - 1)
    else:
        frames = list(range(total))

    fig, ax = plt.subplots(figsize=(max(env.cols * 1.0, 7), max(env.rows * 0.8, 5)))

    # Compute global min/max for consistent color scale
    all_vals = [v for h in history for v in h.values()]
    vmin, vmax = min(all_vals), max(all_vals)
    if vmin == vmax:
        vmin, vmax = vmin - 1, vmax + 1

    cmap = mcolors.LinearSegmentedColormap.from_list(
        "utility", ["#E53935", "#FFECB3", "#43A047"]
    )
    cmap.set_bad(color="#4a4a4a")

    def _build_grid(frame_idx: int) -> np.ndarray:
        grid = np.full((env.rows, env.cols), np.nan)
        snapshot = history[frames[frame_idx]]
        for state in env.states:
            grid[state[0]][state[1]] = snapshot[state]
        return grid

    im = ax.imshow(
        _build_grid(0), cmap=cmap, interpolation="nearest",
        aspect="equal", vmin=vmin, vmax=vmax,
    )
    texts = []
    for r in range(env.rows):
        row_texts = []
        for c in range(env.cols):
            t = ax.text(c, r, "", ha="center", va="center",
                        fontsize=6, fontfamily="monospace")
            row_texts.append(t)
        texts.append(row_texts)

    ax.set_xticks(range(env.cols))
    ax.set_yticks(range(env.rows))
    plt.colorbar(im, ax=ax, label="Utility", shrink=0.8)
    title_text = ax.set_title("", fontsize=12, fontweight="bold")

    def update(frame_idx: int):
        grid = _build_grid(frame_idx)
        im.set_data(grid)
        title_text.set_text(f"{title} — Iteration {frames[frame_idx]}")
        for r in range(env.rows):
            for c in range(env.cols):
                if not np.isnan(grid[r][c]):
                    texts[r][c].set_text(f"{grid[r][c]:.2f}")
                else:
                    texts[r][c].set_text("W")
        return [im] + [t for row in texts for t in row]

    anim = FuncAnimation(fig, update, frames=len(frames), interval=interval, blit=False)
    anim.save(OUTPUT_DIR / f"{filename}.gif", writer="pillow", fps=8)
    plt.close(fig)
    print(f"  Saved: {OUTPUT_DIR / filename}.gif")


def plot_scaling_comparison(
    sizes: list[int],
    vi_iterations: list[int],
    pi_iterations: list[int],
    vi_times: list[float],
    pi_times: list[float],
    title: str = "Convergence vs. Environment Size",
    filename: str = "scaling",
) -> None:
    """
    Plot how the number of iterations and wall-clock time scale
    with environment size, comparing Value Iteration vs Policy Iteration.
    """
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

    # Iterations comparison
    ax1.plot(sizes, vi_iterations, "o-", label="Value Iteration", linewidth=2, markersize=6)
    ax1.plot(sizes, pi_iterations, "s-", label="Policy Iteration", linewidth=2, markersize=6)
    ax1.set_xlabel("Grid Size (NxN)", fontsize=11)
    ax1.set_ylabel("Iterations to Converge", fontsize=11)
    ax1.set_title("Iterations vs. Grid Size", fontsize=12, fontweight="bold")
    ax1.legend(fontsize=10)
    ax1.grid(True, alpha=0.3)

    # Time comparison
    ax2.plot(sizes, vi_times, "o-", label="Value Iteration", linewidth=2, markersize=6)
    ax2.plot(sizes, pi_times, "s-", label="Policy Iteration", linewidth=2, markersize=6)
    ax2.set_xlabel("Grid Size (NxN)", fontsize=11)
    ax2.set_ylabel("Time (seconds)", fontsize=11)
    ax2.set_title("Computation Time vs. Grid Size", fontsize=12, fontweight="bold")
    ax2.legend(fontsize=10)
    ax2.grid(True, alpha=0.3)

    plt.tight_layout()
    fig.savefig(OUTPUT_DIR / f"{filename}.png", dpi=200, bbox_inches="tight")
    plt.close(fig)
    print(f"  Saved: {OUTPUT_DIR / filename}.png")


def plot_discount_comparison(
    discounts: list[float],
    vi_iterations: list[int],
    pi_iterations: list[int],
    filename: str = "discount_comparison",
) -> None:
    """Plot how discount factor affects convergence speed."""
    fig, ax = plt.subplots(figsize=(8, 5))

    ax.plot(discounts, vi_iterations, "o-", label="Value Iteration", linewidth=2, markersize=6)
    ax.plot(discounts, pi_iterations, "s-", label="Policy Iteration", linewidth=2, markersize=6)
    ax.set_xlabel("Discount Factor (gamma)", fontsize=11)
    ax.set_ylabel("Iterations to Converge", fontsize=11)
    ax.set_title("Convergence vs. Discount Factor", fontsize=12, fontweight="bold")
    ax.legend(fontsize=10)
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    fig.savefig(OUTPUT_DIR / f"{filename}.png", dpi=200, bbox_inches="tight")
    plt.close(fig)
    print(f"  Saved: {OUTPUT_DIR / filename}.png")
