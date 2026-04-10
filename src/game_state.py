from enum import Enum


class GameState(Enum):
    INITIAL_SCREEN = "initial_screen"
    LEVEL_SELECT = "level_select"
    ALGORITHM_SELECT = "algorithm_select"
    HEURISTIC_SELECT = "heuristic_select"
    PLAYING = "playing"
    QUIT = "quit"
