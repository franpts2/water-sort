from enum import Enum


class GameState(Enum):
    """Enumeration of different game states/pages"""
    DIFFICULTY_SELECT = "difficulty_select"
    LEVEL_SELECT = "level_select"
    PLAYING = "playing"
    QUIT = "quit"
