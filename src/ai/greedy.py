from copy import deepcopy
from typing import List, Tuple, Optional, Callable
import heapq

from game.state import Board
from game.moves import validMove, pour
from .utils import make_solver_result


def greedy_solve(initial_board: Board, heuristic_function: Callable[[Board], int]) -> dict:
    """
    Greedy algorithm that expands the node with the lowest heuristic value first.
    
    Args:
        initial_board: The initial board state
        heuristic_function: The heuristic function to evaluate board states
    
    Returns:
        List of moves (tuples of source and destination tube indices) to solve the puzzle,
        or None if no solution is found.
    """
    
    def board_state_to_tuple(board: Board) -> tuple:
        return board.gameState()
    
    # Priority queue: (heuristic_value, counter, board, path)
    pq = []
    counter = 0
    initial_heuristic = heuristic_function(initial_board)
    heapq.heappush(pq, (initial_heuristic, counter, initial_board, []))
    counter += 1
    max_frontier = len(pq)
    analyzed_states = 0
    
    visited = set()
    visited.add(board_state_to_tuple(initial_board))
    
    while pq:
        current_heuristic, _, current_board, path = heapq.heappop(pq)
        
        # Check if puzzle is solved
        if current_board.isSolved():
            return make_solver_result(path, max_frontier=max_frontier, analyzed_states=analyzed_states)

        analyzed_states += 1
        
        # Generate all possible successor states
        for source_idx in range(len(current_board.tubes)):
            for dest_idx in range(len(current_board.tubes)):
                # Skip if same tube
                if source_idx == dest_idx:
                    continue
                
                # Check if move is valid
                source_tube = current_board.tubes[source_idx]
                dest_tube = current_board.tubes[dest_idx]
                
                if not validMove(source_tube, dest_tube):
                    continue
                
                # Make a copy and perform the move
                board_copy = deepcopy(current_board)
                pour(board_copy.tubes[source_idx], board_copy.tubes[dest_idx])
                
                state_tuple = board_state_to_tuple(board_copy)
                
                # Skip if already visited
                if state_tuple in visited:
                    continue
                
                visited.add(state_tuple)
                
                # Calculate heuristic for new state
                new_heuristic = heuristic_function(board_copy)
                new_path = path + [(source_idx, dest_idx)]
                
                # Add to priority queue
                heapq.heappush(pq, (new_heuristic, counter, board_copy, new_path))
                counter += 1
                max_frontier = max(max_frontier, len(pq))
    
    # No solution found
    return make_solver_result(None, max_frontier=max_frontier, analyzed_states=analyzed_states)