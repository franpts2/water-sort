from enum import Enum


class GameState(Enum):
    INITIAL_SCREEN = "initial_screen"
    ALGORITHM_SELECT = "algorithm_select"
    LEVEL_SELECT = "level_select"
    PLAYING = "playing"
    QUIT = "quit"
