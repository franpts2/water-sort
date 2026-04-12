from collections import deque
from copy import deepcopy
from typing import List, Tuple, Optional

from game.state import Board
from game.moves import validMove, pour
from .utils import board_state_to_tuple, make_solver_result


def bfs_solve(initial_board: Board) -> dict:
    # Check if the puzzle is already solved before starting
    if initial_board.isSolved():
        return make_solver_result([], max_frontier=1, analyzed_states=0)

    # The queue will store tuples of: (current_board_state, path_of_moves_taken)
    queue = deque([(initial_board, [])])
    max_frontier = len(queue)
    analyzed_states = 0
    
    # Keep track of visited states to avoid infinite loops and redundant work
    visited = set()
    visited.add(board_state_to_tuple(initial_board))
    
    while queue:
        current_board, path = queue.popleft()
        analyzed_states += 1
        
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
                
                # Check if this new move solves the puzzle
                if board_copy.isSolved():
                    return make_solver_result(path + [(source_idx, dest_idx)], max_frontier=max_frontier, analyzed_states=analyzed_states)
                
                # Convert the new state to a tuple to check if we've seen it
                state_tuple = board_state_to_tuple(board_copy)
                
                # If it's a new state, mark it visited and add to the queue
                if state_tuple not in visited:
                    visited.add(state_tuple)
                    queue.append((board_copy, path + [(source_idx, dest_idx)]))
                    max_frontier = max(max_frontier, len(queue))
                    
    # If the queue empties and no solution was returned, the puzzle is unsolvable
    return make_solver_result(None, max_frontier=max_frontier, analyzed_states=analyzed_states)