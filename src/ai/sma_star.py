from typing import List, Tuple, Optional, Callable, Dict, Set
import heapq

from game.state import Board
from game.moves import validMove, pour
from .utils import board_state_to_tuple, make_solver_result

def sma_star_solve(initial_board: Board, 
                   heuristic: Callable[[Board], int], 
                   mem_limit: int = 1000                    # max nodes in open set
                   ) -> dict:
    
    def reconstruct_path(state: tuple) -> List[Tuple[int, int]]:
        path = []
        current = state
        while (current is not None) and (current in move_to_parent):
            move, parent_state = move_to_parent[current]
            if move is not None:  # skip the initial None move
                path.append(move)
            current = parent_state
        path.reverse()
        return path
    
    # node in heap: (f_score, counter, state_tuple)
    open_set = []
    counter = 0
    
    f_values: Dict[tuple, int] = {}  # state_tuple -> f_value
    move_to_parent: Dict[tuple, Tuple[Tuple[int, int], Optional[tuple]]] = {}  # state -> (move, parent_state)
    in_open_set: Set[tuple] = set()
    
    initial_state = board_state_to_tuple(initial_board)
    initial_h = heuristic(initial_board)
    initial_f = initial_h
    
    heapq.heappush(open_set, (initial_f, counter, initial_state))
    counter += 1
    f_values[initial_state] = initial_f
    move_to_parent[initial_state] = (None, None)
    in_open_set.add(initial_state)
    
    visited = set()
    max_frontier = len(in_open_set)
    analyzed_states = 0
    
    while open_set:
        
        # mem full -> remove worst leaf
        if len(in_open_set) >= mem_limit:
            worst_state = max(in_open_set, key=lambda s: f_values[s])
            worst_f = f_values[worst_state]
            
            # backup value to parent
            move, parent_state = move_to_parent[worst_state]
            if (parent_state is not None) and (parent_state not in visited):
                if parent_state not in f_values:
                    f_values[parent_state] = worst_f
                else:
                    f_values[parent_state] = max(f_values[parent_state], worst_f)
                    
            in_open_set.discard(worst_state)
            
        if not open_set:
            return make_solver_result(None, max_frontier=max_frontier, analyzed_states=analyzed_states)
        
        f_score, _, curr_state = heapq.heappop(open_set)
        in_open_set.discard(curr_state)
        
        # Reconstruct board from state tuple
        curr_board = Board(list(initial_board.tubes[0].__class__(tube.content) for tube in initial_board.tubes))
        path = reconstruct_path(curr_state)
        
        # Replay moves to reach current state
        for src_i, dest_i in path:
            pour(curr_board.tubes[src_i], curr_board.tubes[dest_i])
        
        # check if solved
        if curr_board.isSolved():
            return make_solver_result(path, max_frontier=max_frontier, analyzed_states=analyzed_states)
        
        # skip if visited
        if curr_state in visited:
            continue
        visited.add(curr_state)
        analyzed_states += 1
        
        # expand all successors (in-place modifications with undo)
        for src_i in range(len(curr_board.tubes)):
            for dest_i in range(len(curr_board.tubes)):
                
                if src_i == dest_i:
                    continue
                
                src_tube = curr_board.tubes[src_i]
                dest_tube = curr_board.tubes[dest_i]
                
                if not validMove(src_tube, dest_tube):
                    continue
                
                # 1. Record the size before pouring
                initial_dest_len = len(dest_tube.content)
                
                # 2. make move in-place
                pour(src_tube, dest_tube)
                
                # 3. get new state
                new_state = board_state_to_tuple(curr_board)
                
                # calc costs (current path + 1 for new move)
                g = len(path) + 1
                h = heuristic(curr_board)
                f = g + h
                
                # only add if not visited and either new or better
                if new_state not in visited:
                    if new_state not in f_values or f < f_values[new_state]:
                        f_values[new_state] = f
                        move_to_parent[new_state] = ((src_i, dest_i), curr_state)
                        
                        # add/update in open set
                        if new_state not in in_open_set:
                            heapq.heappush(open_set, (f, counter, new_state))
                            counter += 1
                            in_open_set.add(new_state)
                            max_frontier = max(max_frontier, len(in_open_set))
                
                # 4. UNDO MOVE CORRECTLY
                amount_poured = len(dest_tube.content) - initial_dest_len
                for _ in range(amount_poured):
                    src_tube.content.append(dest_tube.content.pop())
                            
    return make_solver_result(None, max_frontier=max_frontier, analyzed_states=analyzed_states)