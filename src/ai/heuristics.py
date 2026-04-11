from game.state import Board
from ai.heuristic_checks import count_completed, count_pure, count_blocks, count_trapped

# Total Score = (10 * Completed Vials) + (1 * Pure Vials)
def calc_heuristic_simple(board: Board) -> int:
    return (10 * count_completed(board) + count_pure(board))

# Total Score = (100 * Completed Vials) + (10 * Pure Vials)
#               - (1 * Color Blocks) - (5 * Trapped)
def calc_heuristic_advanced(board: Board) -> int:
    return (100 * count_completed(board) + 10 * count_pure(board) - count_blocks(board) - 5 * count_trapped(board))