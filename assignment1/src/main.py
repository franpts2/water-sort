from data.levels import GAME_LEVELS
from src.game.state import Board, Tube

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
print("Is solved?:", myGame.isSolved(1))
#Test level -> RETURNS TRUE
myTest = loadGame(2)
print("Water Sort:", myTest.gameState())
print("Is solved?:", myTest.isSolved(2))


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