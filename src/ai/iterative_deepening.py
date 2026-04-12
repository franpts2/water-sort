from copy import deepcopy
from typing import List, Tuple, Optional

from game.state import Board
from game.moves import validMove, pour
from .utils import board_state_to_tuple, make_solver_result


def iddfs_solve(initial_board: Board, max_depth: int = 200) -> dict:
    """
    Iterative Deepening Depth-First Search (IDDFS).
    Repeats depth-limited search with limits l = 1, 2, 3, ... until a solution is found.
    """

    analyzed_states = 0
    max_frontier = 1

    def depth_limited_search(
        board: Board,
        depth_left: int,
        path: List[Tuple[int, int]],
        path_visited: set,
    ) -> Tuple[Optional[List[Tuple[int, int]]], bool]:
        nonlocal analyzed_states, max_frontier
        # Goal test first, so solutions at the current depth are returned immediately.
        if board.isSolved():
            return path, False

        if depth_left == 0:
            return None, True  # cutoff

        state_tuple = board_state_to_tuple(board)
        path_visited.add(state_tuple)
        analyzed_states += 1
        max_frontier = max(max_frontier, len(path) + 1)

        cutoff_occurred = False

        for source_idx in range(len(board.tubes)):
            for dest_idx in range(len(board.tubes)):
                if source_idx == dest_idx:
                    continue

                source_tube = board.tubes[source_idx]
                dest_tube = board.tubes[dest_idx]

                if not validMove(source_tube, dest_tube):
                    continue

                child_board = deepcopy(board)
                pour(child_board.tubes[source_idx], child_board.tubes[dest_idx])

                child_state = board_state_to_tuple(child_board)
                if child_state in path_visited:
                    continue

                result, cutoff = depth_limited_search(
                    child_board,
                    depth_left - 1,
                    path + [(source_idx, dest_idx)],
                    path_visited,
                )

                if result is not None:
                    path_visited.remove(state_tuple)
                    return result, False

                if cutoff:
                    cutoff_occurred = True

        path_visited.remove(state_tuple)
        return None, cutoff_occurred

    if initial_board.isSolved():
        return make_solver_result([], max_frontier=1, analyzed_states=0)

    for depth_limit in range(1, max_depth + 1):
        result, cutoff = depth_limited_search(initial_board, depth_limit, [], set())
        if result is not None:
            return make_solver_result(result, max_frontier=max_frontier, analyzed_states=analyzed_states)
        if not cutoff:
            return make_solver_result(None, max_frontier=max_frontier, analyzed_states=analyzed_states)

    return make_solver_result(None, max_frontier=max_frontier, analyzed_states=analyzed_states)
