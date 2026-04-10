from game.state import Board
from ai.heuristic_checks import count_completed, count_pure

# Total Score = (10 * Completed Vials) + (1 * Pure Vials)
def calc_heuristic_simple(board: Board) -> int:
    return (10 * count_completed(board) + count_pure(board))

def calc_heuristic_advanced(board: Board) -> int:
    return 0 #TEMP!!!