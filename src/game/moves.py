from .state import Tube

def validMove(tube1: Tube, tube2: Tube):
    return (
        (tube1 is not tube2)
        and (tube1.content)
        and (not tube1.isLocked)
        and (not tube2.isFull())
        and (not tube2.isLocked)
        and (not tube2.content or tube1.top == tube2.top)
    )


def pour(source_tube: Tube, destiny_tube: Tube) -> bool:
    if not validMove(source_tube, destiny_tube):
        return False

    color_to_pour = source_tube.top

    # Keep pouring as long as:
    # 1. The source tube is not empty
    # 2. The top color of the source tube is the same as the one we started pouring
    # 3. The destination tube has room for more liquid
    while (source_tube.content and 
           source_tube.top == color_to_pour and 
           not destiny_tube.isFull()):
        destiny_tube.content.append(source_tube.content.pop())
    return True