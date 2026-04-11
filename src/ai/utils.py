from typing import List, Tuple
from game.state import Board


def board_state_to_tuple(board: Board) -> tuple:
    return board.gameState()
