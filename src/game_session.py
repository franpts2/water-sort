from game_state import GameState
from typing import Optional, List, Callable


class GameSession:
    """Encapsulates all game state variables for clean state management"""
    
    def __init__(self):
        # core game
        self.current_state: GameState = GameState.INITIAL_SCREEN
        self.level_num: Optional[int] = None
        self.available_levels: List = []
        self.play_mode: Optional[str] = None  # "ai" or "human"
        self.running: bool = True
        
        # board and solution
        self.board = None
        self.solution: Optional[List] = None
        self.move_index: int = 0
        self.selected_tube_idx: Optional[int] = None
        
        # level progression
        self.level_start_time_ms: Optional[int] = None
        self.level_move_count: int = 0
        self.level_completed_score: Optional[int] = None
        self.algorithm_computation_time_ms: int = 0
        
        # algorithm selection
        self.algorithm: Optional[str] = None
        self.heuristic: Optional[str] = None  # "SIMPLE" or "ADVANCED"
        self.heuristic_function: Optional[Callable] = None
        
        # ui state tracking
        self.instructions_previous_state: Optional[GameState] = None
        self.heuristics_info_previous_state: Optional[GameState] = None
        
        # ai move execution 
        self.last_ai_move_time: int = 0
        self.ai_move_delay_ms: int = 350
    
    def reset_level(self):
        self.board = None
        self.solution = None
        self.move_index = 0
        self.level_move_count = 0
        self.level_completed_score = None
        self.algorithm_computation_time_ms = 0
        self.level_start_time_ms = None
        self.selected_tube_idx = None
    
    def reset_algorithm_selection(self):
        self.algorithm = None
        self.heuristic = None
        self.heuristic_function = None
        self.reset_level()
    
    def should_execute_next_ai_move(self, current_time_ms: int) -> bool:
        return (current_time_ms - self.last_ai_move_time) > self.ai_move_delay_ms
    
    def update_last_ai_move_time(self, current_time_ms: int):
        self.last_ai_move_time = current_time_ms
