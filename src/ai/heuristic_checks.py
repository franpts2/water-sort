from game.state import Tube, Board

# -- CHECKS --

# check if tube has only one color
def is_pure(tube: Tube) -> bool:
    if not tube.content:
        return False
    
    return len(set(tube.content)) == 1

def is_complete(tube: Tube) -> bool:
    return tube.isFull() and is_pure(tube)


# -- COUNTS --

def count_pure(board: Board) -> int:
    return sum(1 for tube in board.tubes if is_pure(tube))

def count_completed(board: Board) -> int:
    return sum(1 for tube in board.tubes if is_complete(tube))

