from game.state import Tube, Board

# -- CHECKS --

# check if tube has only one color
def is_pure(tube: Tube) -> bool:
    if not tube.content:
        return False
    
    return len(set(tube.content)) == 1

def is_complete(tube: Tube) -> bool:
    return tube.isFull() and is_pure(tube)

def blocks_in_tube(tube: Tube) -> int:

    if not tube.content:
        return 0
  
    blocks = 1

    for i in range(1, len(tube.content)):

        if tube.content[i] != tube.content[i - 1]:
            blocks += 1
            return blocks
       

# -- COUNTS --

def count_pure(board: Board) -> int:
    return sum(1 for tube in board.tubes if is_pure(tube))

def count_completed(board: Board) -> int:
    return sum(1 for tube in board.tubes if is_complete(tube))

def count_blocks(board: Board) -> int:
    return sum(blocks_in_tube(tube) for tube in board.tubes)

def count_trapped(board: Board) -> int:
    return sum(max(0, blocks_in_tube(tube) - 1) for tube in board.tubes)