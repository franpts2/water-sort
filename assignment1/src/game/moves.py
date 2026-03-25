from .state import Tube

def validMove(tube1: Tube, tube2: Tube):
    if tube1.content and tube1.top == tube2.top:
        return True
    return False
