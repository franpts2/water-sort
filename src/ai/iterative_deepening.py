from copy import deepcopy
from typing import List, Tuple, Optional

from game.state import Board
from game.moves import validMove, pour
from .utils import board_state_to_tuple, make_solver_result


def iddfs_solve(initial_board: Board, max_depth: int = 200) -> dict:
    """
    Iterative Deepening Depth-First Search (IDDFS) with Graph Search elements.
    """

    analyzed_states = 0
    max_frontier = 1

    def depth_limited_search(
        board: Board,
        depth_left: int,
        path: List[Tuple[int, int]],
        visited: dict,
    ) -> Tuple[Optional[List[Tuple[int, int]]], bool]:
        nonlocal analyzed_states, max_frontier
        
        if board.isSolved():
            return path, False

        if depth_left == 0:
            return None, True  # cutoff

        state_tuple = board_state_to_tuple(board)
        
        # Transposition Table Check:
        # If we have visited this exact state previously during this depth iteration
        # and we had AT LEAST as much depth left as we do now, skip it.
        if visited.get(state_tuple, -1) >= depth_left:
            return None, False # We don't return True here because the cutoff would have been handled by the better path

        visited[state_tuple] = depth_left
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

                result, cutoff = depth_limited_search(
                    child_board,
                    depth_left - 1,
                    path + [(source_idx, dest_idx)],
                    visited,
                )

                if result is not None:
                    return result, False

                if cutoff:
                    cutoff_occurred = True

        return None, cutoff_occurred

    if initial_board.isSolved():
        return make_solver_result([], max_frontier=1, analyzed_states=0)

    for depth_limit in range(1, max_depth + 1):
        # We pass a fresh dictionary for every new depth limit
        result, cutoff = depth_limited_search(initial_board, depth_limit, [], {})
        
        if result is not None:
            return make_solver_result(result, max_frontier=max_frontier, analyzed_states=analyzed_states)
        if not cutoff:
            return make_solver_result(None, max_frontier=max_frontier, analyzed_states=analyzed_states)

    return make_solver_result(None, max_frontier=max_frontier, analyzed_states=analyzed_states)
