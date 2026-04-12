from copy import deepcopy
from typing import List, Tuple, Optional, Callable

from game.state import Board
from game.moves import validMove, pour
from .utils import board_state_to_tuple, make_solver_result

def ida_star_solve(initial_board: Board, heuristic: Callable[[Board], int]) -> dict:
    analyzed_states = 0
    max_frontier = 1
    
    def search(board: Board, path: List[Tuple[int, int]], g: int, threshold: int, visited_g: dict) -> Tuple[Optional[List[Tuple[int, int]]], int]:
        nonlocal analyzed_states, max_frontier
        h = heuristic(board)
        f = g + h
        
        # if f exceeds threshold, return f as candidate for next iteration
        if f > threshold:
            return None, f
        
        # check if puzzle is solved
        if board.isSolved():
            return path, threshold
        
        state_tuple = board_state_to_tuple(board)
        
        # Transposition Table Check:
        # If we reached this exact state before with an equal or cheaper cost (g), skip it.
        if visited_g.get(state_tuple, float('inf')) <= g:
            return None, float('inf')
        
        visited_g[state_tuple] = g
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

                # Use deepcopy and the REAL pour function so it matches the game UI
                child_board = deepcopy(board)
                pour(child_board.tubes[source_i], child_board.tubes[dest_i])
                
                result, new_threshold = search(
                    child_board, 
                    path + [(source_i, dest_i)], 
                    g + 1, 
                    threshold, 
                    visited_g
                )

                # if solution found, bubble it up immediately
                if result is not None:
                    return result, threshold
                
                # track minimum threshold that exceeded current one
                if new_threshold < min_threshold:
                    min_threshold = new_threshold

        return None, min_threshold
    
    # init threshold w heuristic value of initial state
    initial_h = heuristic(initial_board)
    threshold = initial_h
    
    # iteratively deepen the search
    while True:
        # Create a fresh visited dictionary for each iteration limit
        visited_g = {}
        
        result, new_threshold = search(initial_board, [], 0, threshold, visited_g)
        
        # if solution found, return it
        if result is not None:
            return make_solver_result(result, max_frontier=max_frontier, analyzed_states=analyzed_states)
        
        # if no smaller threshold found, no solution exists
        if new_threshold == float('inf'):
            return make_solver_result(None, max_frontier=max_frontier, analyzed_states=analyzed_states)
        
        # update threshold for next iteration
        threshold = new_threshold
