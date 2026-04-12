from enum import Enum


class GameState(Enum):
    INITIAL_SCREEN = "initial_screen"
    INSTRUCTIONS = "instructions"
    LEVEL_SELECT = "level_select"
    ALGORITHM_SELECT = "algorithm_select"
    HEURISTIC_SELECT = "heuristic_select"
    HEURISTICS_INFO = "heuristics_info"
    PLAYING = "playing"
    QUIT = "quit"
