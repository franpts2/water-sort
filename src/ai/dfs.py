from collections import deque
from copy import deepcopy
from typing import List, Tuple, Optional

from game.state import Board
from game.moves import validMove, pour


def dfs_solve(initial_board: Board) -> Optional[List[Tuple[int, int]]]:
    
    def board_state_to_tuple(board: Board) -> tuple:
        return board.gameState()
    
    def dfs(board: Board, path: List[Tuple[int, int]], visited: set) -> Optional[List[Tuple[int, int]]]:
        # check if puzzle is solved
        if board.isSolved():
            return path
        
        # convert current state to tuple for tracking
        state_tuple = board_state_to_tuple(board)
        
        # skip if already visited
        if state_tuple in visited:
            return None
        
        visited.add(state_tuple)
        
        # try all possible moves
        for source_idx in range(len(board.tubes)):
            for dest_idx in range(len(board.tubes)):
                # skip if same tube
                if source_idx == dest_idx:
                    continue
                
                # check if move is valid
                source_tube = board.tubes[source_idx]
                dest_tube = board.tubes[dest_idx]
                
                if not validMove(source_tube, dest_tube):
                    continue
                
                # make a copy of the board and perform the move
                board_copy = deepcopy(board)
                pour(board_copy.tubes[source_idx], board_copy.tubes[dest_idx])
                
                # recursively explore
                result = dfs(board_copy, path + [(source_idx, dest_idx)], visited)
                
                if result is not None:
                    return result
        
        return None
    
    # start DFS from initial board state
    visited = set()
    solution = dfs(initial_board, [], visited)
    
    return solution