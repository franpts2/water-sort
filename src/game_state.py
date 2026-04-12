from enum import Enum


from enum import Enum, auto

class GameState(Enum):
    INITIAL_SCREEN = auto()
    INSTRUCTIONS = auto()
    ALGOS_OVERVIEW = auto()
    LEVEL_SELECT = auto()
    ALGORITHM_SELECT = auto()
    HEURISTIC_SELECT = auto()
    HEURISTICS_INFO = auto()
    COMPUTING = auto()
    PLAYING = auto()
    LEVEL_COMPLETED = auto()
    GAME_OVER = auto()

