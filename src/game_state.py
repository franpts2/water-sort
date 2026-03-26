from enum import Enum


class GameState(Enum):
    LEVEL_SELECT = "level_select"
    PLAYING = "playing"
    QUIT = "quit"
