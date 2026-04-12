from typing import Dict, List, Optional, Tuple
from game.state import Board


def board_state_to_tuple(board: Board) -> tuple:
    return board.gameState()


def make_solver_result(
    path: Optional[List[Tuple[int, int]]],
    max_frontier: int,
    analyzed_states: int,
) -> Dict[str, object]:
    return {
        "path": path,
        "max_frontier": max_frontier,
        "analyzed_states": analyzed_states,
    }
