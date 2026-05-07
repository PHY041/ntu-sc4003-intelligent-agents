"""
SC4003 Assignment 1 - Maze Environment
Defines the MDP maze environment with configurable grid, rewards, and transitions.
"""

import numpy as np
from typing import Optional

# Cell types
WALL = "W"
GREEN = "G"   # reward +1
BROWN = "B"   # reward -1
WHITE = "."   # reward -0.05
START = "S"   # reward -0.05 (same as white, just marks start)

# Actions: UP=0, DOWN=1, LEFT=2, RIGHT=3
UP, DOWN, LEFT, RIGHT = 0, 1, 2, 3
ACTIONS = [UP, DOWN, LEFT, RIGHT]
ACTION_NAMES = {UP: "UP", DOWN: "DOWN", LEFT: "LEFT", RIGHT: "RIGHT"}
ACTION_SYMBOLS = {UP: "\u2191", DOWN: "\u2193", LEFT: "\u2190", RIGHT: "\u2192"}

# Movement deltas: (row_delta, col_delta)
ACTION_DELTAS = {
    UP: (-1, 0),
    DOWN: (1, 0),
    LEFT: (0, -1),
    RIGHT: (0, 1),
}

# Perpendicular actions for stochastic transitions
PERPENDICULAR = {
    UP: [LEFT, RIGHT],
    DOWN: [LEFT, RIGHT],
    LEFT: [UP, DOWN],
    RIGHT: [UP, DOWN],
}

# Reward values
REWARDS = {
    GREEN: +1.0,
    BROWN: -1.0,
    WHITE: -0.05,
    START: -0.05,
}


class MazeEnvironment:
    """
    Grid-world MDP environment.
    Supports walls, colored reward tiles, and optional wormholes (teleportation).
    """

    def __init__(
        self,
        grid: list[list[str]],
        discount: float = 0.99,
        p_intended: float = 0.8,
        p_sidestep: float = 0.1,
        wormholes: Optional[dict[tuple[int, int], tuple[int, int]]] = None,
    ):
        """
        Args:
            grid: 2D list of cell type strings (WALL, GREEN, BROWN, WHITE, START).
            discount: Discount factor gamma.
            p_intended: Probability of moving in the intended direction.
            p_sidestep: Probability of moving in each perpendicular direction.
            wormholes: Dict mapping (row, col) -> (row, col) for teleportation tiles.
                       When an agent lands on a wormhole entry, it is instantly
                       teleported to the exit. This is a deterministic post-move
                       transformation and preserves the Markov property.
        """
        self.grid = grid
        self.rows = len(grid)
        self.cols = len(grid[0])
        self.discount = discount
        self.p_intended = p_intended
        self.p_sidestep = p_sidestep
        self.wormholes = wormholes or {}

        # Build list of non-wall states
        self.states: list[tuple[int, int]] = []
        for r in range(self.rows):
            for c in range(self.cols):
                if grid[r][c] != WALL:
                    self.states.append((r, c))

        self.num_states = len(self.states)
        self.state_index = {s: i for i, s in enumerate(self.states)}

    def is_wall(self, r: int, c: int) -> bool:
        """Check if a cell is a wall or out of bounds."""
        if r < 0 or r >= self.rows or c < 0 or c >= self.cols:
            return True
        return self.grid[r][c] == WALL

    def reward(self, r: int, c: int) -> float:
        """Get the reward for a given cell."""
        return REWARDS.get(self.grid[r][c], -0.05)

    def _move(self, r: int, c: int, action: int) -> tuple[int, int]:
        """
        Attempt to move from (r, c) in the given direction.
        If the target is a wall or out of bounds, the agent stays in place.
        If the target is a wormhole entry, the agent is teleported.
        """
        dr, dc = ACTION_DELTAS[action]
        nr, nc = r + dr, c + dc
        if self.is_wall(nr, nc):
            nr, nc = r, c  # bounce back

        # Apply wormhole teleportation if applicable
        if (nr, nc) in self.wormholes:
            nr, nc = self.wormholes[(nr, nc)]

        return nr, nc

    def get_transition_probs(
        self, r: int, c: int, action: int
    ) -> list[tuple[float, tuple[int, int]]]:
        """
        Get the transition probabilities for taking an action from (r, c).
        Returns a list of (probability, (next_row, next_col)) tuples.
        """
        outcomes: dict[tuple[int, int], float] = {}

        # Intended direction: probability p_intended
        intended_next = self._move(r, c, action)
        outcomes[intended_next] = outcomes.get(intended_next, 0.0) + self.p_intended

        # Perpendicular directions: probability p_sidestep each
        for perp_action in PERPENDICULAR[action]:
            perp_next = self._move(r, c, perp_action)
            outcomes[perp_next] = outcomes.get(perp_next, 0.0) + self.p_sidestep

        return list(outcomes.items())

    def get_name(self) -> str:
        """Return a description of the environment."""
        name = f"{self.rows}x{self.cols} maze ({self.num_states} states)"
        if self.wormholes:
            name += f" with {len(self.wormholes)} wormhole(s)"
        return name


# ============================================================
# Pre-defined maze layouts
# ============================================================

# Part 1: The assignment maze (6x6)
PART1_GRID = [
    [GREEN, WALL,  GREEN, WHITE, WHITE, GREEN],
    [WHITE, BROWN, WHITE, GREEN, WALL,  BROWN],
    [WHITE, WHITE, BROWN, WHITE, GREEN, WHITE],
    [WHITE, START, BROWN, WHITE, WHITE, GREEN],
    [WALL,  WALL,  WALL,  BROWN, WHITE, WHITE],
    [WHITE, WHITE, WHITE, WHITE, WHITE, WHITE],
]


def create_part1_env(discount: float = 0.99) -> MazeEnvironment:
    """Create the assignment Part 1 environment."""
    return MazeEnvironment(grid=PART1_GRID, discount=discount)


def create_wormhole_env(discount: float = 0.99) -> MazeEnvironment:
    """
    Create a 10x10 maze with wormholes for Part 2.
    The maze features:
    - A larger state space (100 cells minus walls)
    - Strategic wormhole pairs that create non-local transitions
    - Mixed reward zones requiring careful navigation
    """
    grid = [
        [WHITE, WHITE, BROWN, WHITE, WHITE, WHITE, WALL,  WHITE, WHITE, GREEN],
        [WHITE, WALL,  WALL,  WHITE, BROWN, WHITE, WHITE, WHITE, WALL,  WHITE],
        [WHITE, WHITE, WHITE, WHITE, WALL,  WHITE, BROWN, WHITE, WHITE, WHITE],
        [WALL,  WHITE, BROWN, WHITE, WHITE, WHITE, WALL,  WHITE, GREEN, WHITE],
        [WHITE, WHITE, WALL,  WHITE, GREEN, WHITE, WHITE, WHITE, WALL,  WHITE],
        [WHITE, BROWN, WHITE, WHITE, WALL,  WALL,  WHITE, WHITE, WHITE, WHITE],
        [WHITE, WALL,  WHITE, GREEN, WHITE, WHITE, BROWN, WHITE, WALL,  WHITE],
        [WHITE, WHITE, WHITE, WALL,  WHITE, WHITE, WHITE, WHITE, WHITE, GREEN],
        [GREEN, WHITE, WALL,  WHITE, WHITE, BROWN, WALL,  WHITE, BROWN, WHITE],
        [WHITE, WHITE, WHITE, WHITE, WALL,  WHITE, WHITE, WHITE, WHITE, START],
    ]

    # Wormhole pairs: entry -> exit
    # Wormhole A: bottom-left corner (9,0) <-> top-right area (0,8)
    # Wormhole B: middle-left (5,0) <-> middle-right (4,9)
    wormholes = {
        (9, 0): (0, 8),   # wormhole A: teleport from bottom-left to top-right
        (0, 8): (9, 0),   # wormhole A: bidirectional
        (5, 0): (4, 9),   # wormhole B: teleport from mid-left to mid-right
        (4, 9): (5, 0),   # wormhole B: bidirectional
    }

    return MazeEnvironment(grid=grid, discount=discount, wormholes=wormholes)


def create_scaled_maze(size: int, wall_density: float = 0.2,
                       reward_density: float = 0.1,
                       seed: int = 42, discount: float = 0.99) -> MazeEnvironment:
    """
    Generate a random maze of given size for scaling experiments.
    Used in Part 2 to study convergence vs. environment complexity.
    """
    rng = np.random.default_rng(seed)
    grid = [[WHITE for _ in range(size)] for _ in range(size)]

    for r in range(size):
        for c in range(size):
            if (r, c) == (size - 1, size - 1):
                grid[r][c] = START
                continue
            roll = rng.random()
            if roll < wall_density:
                grid[r][c] = WALL
            elif roll < wall_density + reward_density / 2:
                grid[r][c] = GREEN
            elif roll < wall_density + reward_density:
                grid[r][c] = BROWN

    # Ensure start cell is reachable (clear a path around it)
    grid[size - 1][size - 1] = START
    if size > 1:
        grid[size - 2][size - 1] = WHITE
        grid[size - 1][size - 2] = WHITE

    return MazeEnvironment(grid=grid, discount=discount)
