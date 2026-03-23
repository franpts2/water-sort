class Tube:
    def __init__(self, stColors):
        self.capacity = 4
        self.content = []
        for color in stColors:
            self.content.append(color)

class Board:
    def __init__(self, stTubes):
        self.tubes = []
        for t in stTubes:
            self.tubes.append(t)