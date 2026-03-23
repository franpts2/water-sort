from dataclasses import dataclass

#dataclass = struct kinda
@dataclass
class Level:
    start: tuple
    goal: tuple

GAME_LEVELS = {
    1: Level(start = ((), (1, 2, 1, 2), (2, 2, 1, 1)),
             goal = ((), (1, 1, 1, 1), (2, 2, 2, 2))),
    
    # delete later -> just to test the win condition before pour is implemented
    2: Level (start = ((), (1, 1, 1, 1), (2, 2, 2, 2)),
              goal = ((), (1, 1, 1, 1), (2, 2, 2, 2)))
}
