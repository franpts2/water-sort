from game.state import Board
from ai.heuristic_checks import count_completed, count_pure, count_blocks, count_trapped

# lower is better. A solved board should be close to 0.
def calc_heuristic_simple(board: Board) -> int:
    non_empty_tubes = sum(1 for tube in board.tubes if tube.content)
    remaining_completed = max(0, non_empty_tubes - count_completed(board))
    remaining_pure = max(0, non_empty_tubes - count_pure(board))
    return (10 * remaining_completed) + remaining_pure

# lower is better - penalize unfinished structure and disorder
def calc_heuristic_advanced(board: Board) -> int:
    non_empty_tubes = sum(1 for tube in board.tubes if tube.content)
    completed = count_completed(board)
    pure = count_pure(board)
    blocks = count_blocks(board)
    trapped = count_trapped(board)

    remaining_completed = max(0, non_empty_tubes - completed)
    remaining_pure = max(0, non_empty_tubes - pure)
    extra_blocks = max(0, blocks - non_empty_tubes)

    return (100 * remaining_completed) + (10 * remaining_pure) + extra_blocks + (5 * trapped)