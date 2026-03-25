from .state import Tube

def validMove(tube1: Tube, tube2: Tube):
    return (tube1 is not tube2) and (tube1.content) and (not tube2.isFull()) and (tube1.top == tube2.top)