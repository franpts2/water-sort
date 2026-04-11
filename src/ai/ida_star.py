from typing import List, Tuple, Optional, Callable

from game.state import Board
from game.moves import validMove, pour


def ida_star_solve(initial_board: Board, heuristic: Callable[[Board], int]) -> Optional[List[Tuple[int, int]]]:
    
    def board_state_to_tuple(board: Board) -> tuple:
        return board.gameState()
    
    def search(board: Board, path: List[Tuple[int, int]], g: int, threshold: int, visited: set) -> Tuple[Optional[List[Tuple[int, int]]], int]:
        h = heuristic(board)
        f = g + h
        
        # if f exceeds threshold, f as candidate for next iteration
        if f > threshold:
            return None, f
        
        # check if puzzle is solved
        if board.isSolved():
            return path, threshold
        
        # convert current state to tuple for tracking
        state_tuple = board_state_to_tuple(board)
        
        # skip if already visited in this iteration
        if state_tuple in visited:
            return None, float('inf')
        
        visited.add(state_tuple)
        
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
                
                # make the move on the board
                pour(source_tube, dest_tube)
                
                new_path = path + [(source_i, dest_i)]
                result, new_threshold = search(board, new_path, g + 1, threshold, visited)
                
                # if solution found, return it
                if result is not None:
                    return result, threshold
                
                # undo the move
                popped_element = dest_tube.content.pop()
                source_tube.content.append(popped_element)
                
                # track minimum threshold that exceeded current one
                if new_threshold < min_threshold:
                    min_threshold = new_threshold
        
        return None, min_threshold
    
    # init threshold w heuristic value of initial state
    initial_h = heuristic(initial_board)
    threshold = initial_h
    
    # iteratively deepen the search
    while True:
        visited = set()
        result, new_threshold = search(initial_board, [], 0, threshold, visited)
        
        # if solution found, return it
        if result is not None:
            return result
        
        # if no smaller threshold found, no solution exists
        if new_threshold == float('inf'):
            return None
        
        # update threshold for next iteration
        threshold = new_threshold
