
class Tube:
    def __init__(self, stColors):
        self.capacity = 4
        self.content = []
        for color in stColors:
            self.content.append(color)
    
    #returns tuple of tube -> (1,1,1,1)
    def tubeState(self):
        return tuple(self.content)
    
    def isFull(self):
        return len(self.content) == self.capacity
    
    @property
    def top(self):
        return self.content[-1] if self.content else None

class Board:
    def __init__(self, stTubes):
        self.tubes = []
        for t in stTubes:
            self.tubes.append(t)
    
    #returns tuple of board -> ((1,1,1,1),())
    def gameState(self):
        curStates = []
        for t in self.tubes:
            curStates.append(t.tubeState())

        return tuple(curStates)
    
    # returns true or false for board/level completion
    def isSolved(self):
        for tube_state in self.gameState():
            if len(tube_state) > 1:
                # check if all colors in the tube are the same
                if len(set(tube_state)) > 1:
                    return False
        return True
    