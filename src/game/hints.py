from typing import Optional, Tuple
from game.state import Board
from game.moves import pour
from ai.a_star import a_star_solve
from ai.heuristics import calc_heuristic_advanced


def get_next_hint_move(board: Board) -> Optional[Tuple[int, int]]:
    if board is None or board.isSolved():
        return None
    
    # solve from current board state using A* with advanced heuristic
    hint_solution = a_star_solve(board, calc_heuristic_advanced)
    
    # hint_solution is a dict with "path", "max_frontier", "analyzed_states"
    path = hint_solution.get("path")
    if path and len(path) > 0:
        return path[0]  # return 1st move
    
    return None


def apply_hint(board: Board) -> bool:
    hint_move = get_next_hint_move(board)
    
    if hint_move is None:
        return False
    
    source_idx, dest_idx = hint_move
    
    try:
        pour(board.tubes[source_idx], board.tubes[dest_idx])
        return True
    except Exception as e:
        print(f"Error applying hint: {e}")
        return False
