from typing import List, Tuple, Optional, Callable

from game.state import Board
from game.moves import validMove, pour
from .utils import board_state_to_tuple, make_solver_result


def ida_star_solve(initial_board: Board, heuristic: Callable[[Board], int]) -> dict:
    analyzed_states = 0
    max_frontier = 1
    
    def search(board: Board, path: List[Tuple[int, int]], g: int, threshold: int, visited: set, state_tuple: tuple) -> Tuple[Optional[List[Tuple[int, int]]], int]:
        nonlocal analyzed_states, max_frontier
        h = heuristic(board)
        f = g + h
        
        # if f exceeds threshold, f as candidate for next iteration
        if f > threshold:
            return None, f
        
        # check if puzzle is solved
        if board.isSolved():
            return path.copy(), threshold
        
        # skip if already visited in this iteration
        if state_tuple in visited:
            return None, float('inf')
        
        visited.add(state_tuple)
        analyzed_states += 1
        max_frontier = max(max_frontier, len(path) + 1)
        
        min_threshold = float('inf')
        
        # try all possible moves
        for source_i in range(len(board.tubes)):
            for dest_i in range(len(board.tubes)):
                # skip same tube
                if source_i == dest_i:
                    continue
                
                source_tube = board.tubes[source_i]
                dest_tube = board.tubes[dest_i]
                
                # check if move is valid
                if not validMove(source_tube, dest_tube):
                    continue

                # apply one reversible move
                moved_color = source_tube.content.pop()
                dest_tube.content.append(moved_color)
                
                # append to mutable path (no new list allocation)
                path.append((source_i, dest_i))
                
                # compute new state tuple
                new_state_tuple = board_state_to_tuple(board)
                result, new_threshold = search(board, path, g + 1, threshold, visited, new_state_tuple)

                # undo the move and path
                dest_tube.content.pop()
                source_tube.content.append(moved_color)
                path.pop()

                # if solution found, return it after restoring state
                if result is not None:
                    visited.remove(state_tuple)
                    return result, threshold
                
                # track minimum threshold that exceeded current one
                if new_threshold < min_threshold:
                    min_threshold = new_threshold

        # remove current node from recursion stack before backtracking
        visited.remove(state_tuple)
        return None, min_threshold
    
    # init threshold w heuristic value of initial state
    initial_h = heuristic(initial_board)
    threshold = initial_h
    
    # iteratively deepen the search
    while True:
        visited = set()
        initial_state_tuple = board_state_to_tuple(initial_board)
        result, new_threshold = search(initial_board, [], 0, threshold, visited, initial_state_tuple)
        
        # if solution found, return it
        if result is not None:
            return make_solver_result(result, max_frontier=max_frontier, analyzed_states=analyzed_states)
        
        # if no smaller threshold found, no solution exists
        if new_threshold == float('inf'):
            return make_solver_result(None, max_frontier=max_frontier, analyzed_states=analyzed_states)
        
        # update threshold for next iteration
        threshold = new_threshold
