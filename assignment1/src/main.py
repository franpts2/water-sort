from pathlib import Path
from assignment1.src.game.levels import LevelParser
from src.game.state import Board, Tube

# Parse the level file
_parser = LevelParser(Path(__file__).parent.parent / "data" / "level1.json")
GAME_LEVELS = _parser.parse()

#import pygame

# returns a Board object (containing tubes)
def loadGame(level):
    tupData = GAME_LEVELS[level].start

    myTubes = []

    for t in tupData:
        myTubes.append(Tube(t))
    
    return Board(myTubes)

#First Level load & Test if solved -> RETURNS FALSE
myGame = loadGame(1)
print("Water Sort:", myGame.gameState())
print("Is solved?:", myGame.isSolved())
#Test level -> RETURNS TRUE
myTest = loadGame(2)
print("Water Sort:", myTest.gameState())
print("Is solved?:", myTest.isSolved())

"""
pygame.init()
screen = pygame.display.set_mode((800,600))
pygame.display.set_caption("Water Sort")
clock = pygame.time.Clock()

# game loop
running = True
while running:
    
    # 1. inputs
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
    # 2. draw things
    screen.fill((245, 173, 100)) # temp background
 
    # 3. update screen
    pygame.display.flip()
    clock.tick(60)
    
pygame.quit()
"""