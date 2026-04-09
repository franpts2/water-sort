from .state import Tube

def validMove(tube1: Tube, tube2: Tube):
    return (
        (tube1 is not tube2)
        and (tube1.content)
        and (not tube2.isFull())
        and (not tube2.content or tube1.top == tube2.top)
    )


def pour(source_tube: Tube, destiny_tube: Tube) -> bool:
    if not validMove(source_tube, destiny_tube):
        return False

    destiny_tube.content.append(source_tube.content.pop())
    return True