from .state import Tube

def validMove(tube1: Tube, tube2: Tube):
    if tube1.content and tube1.content[-1] == tube2.content[-1]:
        return True
    return False
