import heapq
from copy import deepcopy
from typing import List, Tuple, Optional

from game.state import Board
from game.moves import validMove, pour
from .utils import board_state_to_tuple, make_solver_result


def ucs_solve(initial_board: Board) -> dict:
    # Priority queue stores tuples of: (cumulative_cost, insertion_order, current_board, path_taken)
    # The insertion_order (counter) is crucial to break ties if two paths have the same cost,
    # preventing heapq from trying to compare the custom Board objects.
    counter = 0
    pq = []
    
    # Push initial state with a cost of 0
    heapq.heappush(pq, (0, counter, initial_board, []))
    max_frontier = len(pq)
    analyzed_states = 0
    
    # Track visited states
    visited = set()
    
    while pq:
        # Pop the state with the lowest cost
        cost, _, current_board, path = heapq.heappop(pq)
        
        state_tuple = board_state_to_tuple(current_board)
        
        # If we have already fully processed this state from a cheaper or equal path, skip it
        if state_tuple in visited:
            continue
            
        visited.add(state_tuple)
        analyzed_states += 1
        
        # Unlike BFS which can check before pushing, standard UCS checks for the goal 
        # when the state is popped from the priority queue to guarantee the lowest cost.
        if current_board.isSolved():
            return make_solver_result(path, max_frontier=max_frontier, analyzed_states=analyzed_states)
            
        # Try all possible moves from the current board state
        for source_idx in range(len(current_board.tubes)):
            for dest_idx in range(len(current_board.tubes)):
                # Skip if it's the same tube
                if source_idx == dest_idx:
                    continue
                
                source_tube = current_board.tubes[source_idx]
                dest_tube = current_board.tubes[dest_idx]
                
                # Check if the move is valid
                if not validMove(source_tube, dest_tube):
                    continue
                
                # Make a copy of the board and perform the move
                board_copy = deepcopy(current_board)
                pour(board_copy.tubes[source_idx], board_copy.tubes[dest_idx])
                
                new_state_tuple = board_state_to_tuple(board_copy)
                
                # If we haven't expanded this state yet, add it to the priority queue
                if new_state_tuple not in visited:
                    counter += 1
                    new_cost = cost + 1 # Each pour counts as 1 move (cost of 1)
                    heapq.heappush(pq, (new_cost, counter, board_copy, path + [(source_idx, dest_idx)]))
                    max_frontier = max(max_frontier, len(pq))
                    
    # If the priority queue empties and no solution was found
    return make_solver_result(None, max_frontier=max_frontier, analyzed_states=analyzed_states)