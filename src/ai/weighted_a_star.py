from copy import deepcopy
from typing import List, Tuple, Optional, Callable
import heapq

from game.state import Board
from game.moves import validMove, pour
from .utils import board_state_to_tuple, make_solver_result


def weighted_a_star_solve(initial_board: Board, heuristic: Callable[[Board], int], weight: float = 1.5) -> dict:
    
    
    # priority queue: (f_score, counter, board, path)
    open_set = []
    counter = 0     # ensures FIFO for equal f_scores
    
    initial_h = heuristic(initial_board)
    initial_f = 0 + weight * initial_h  # g=0 at start, apply weight to h
    heapq.heappush(open_set, (initial_f, counter, initial_board, []))
    counter += 1
    max_frontier = len(open_set)
    analyzed_states = 0
    
    visited = set()
    
    while open_set:
        f_score, _, curr_board, path = heapq.heappop(open_set)
        
        # check if solved
        if curr_board.isSolved():
            return make_solver_result(path, max_frontier=max_frontier, analyzed_states=analyzed_states)
        
        # skip if visited
        state_tuple = board_state_to_tuple(curr_board)
        if state_tuple in visited:
            continue
        visited.add(state_tuple)
        analyzed_states += 1
        
        # try all possible moves
        for source_i in range(len(curr_board.tubes)):
            for dest_i in range(len(curr_board.tubes)):
                if source_i == dest_i:
                    continue
                
                source_tube = curr_board.tubes[source_i]
                dest_tube = curr_board.tubes[dest_i]
                
                if not validMove(source_tube, dest_tube):
                    continue
                
                # create new board state
                new_board = deepcopy(curr_board)
                pour(new_board.tubes[source_i], new_board.tubes[dest_i])
                
                new_path = path + [(source_i, dest_i)]
                g = len(new_path)  # cost = n moves
                h = heuristic(new_board)
                f = g + weight * h  # weighted A* formula: f = g + w*h
                
                new_state = board_state_to_tuple(new_board)
                if new_state not in visited:
                    heapq.heappush(open_set, (f, counter, new_board, new_path))
                    counter += 1
                    max_frontier = max(max_frontier, len(open_set))
                    
    return make_solver_result(None, max_frontier=max_frontier, analyzed_states=analyzed_states)
