
class Tube:
    def __init__(self, stColors):
        self.capacity = 4
        self.content = list(stColors)
    
    #returns tuple of tube -> (1,1,1,1)
    def tubeState(self):
        return tuple(self.content)
    
    def isFull(self):
        return len(self.content) == self.capacity

    @property
    def isLocked(self):
        return len(self.content) == self.capacity and len(set(self.content)) == 1
    
    @property
    def top(self):
        return self.content[-1] if self.content else None

class Board:
    def __init__(self, stTubes):
        self.tubes = list(stTubes)
    
    #returns tuple of board -> ((1,1,1,1),())
    def gameState(self):
        return tuple(t.tubeState() for t in self.tubes)
    
    # returns true or false for board/level completion
    def isSolved(self):
        return all(len(tube) == 0 or (len(tube) == 4 and len(set(tube)) == 1) for tube in self.gameState())
    