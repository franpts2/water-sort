from data.levels import GAME_LEVELS, TEST_LEVELS
from src.game.state import Board, Tube

#import pygame

# returns a Board object (containing tubes)
def load_game(level):
    tupData = GAME_LEVELS[level]

    myTubes = []

    for t in tupData:
        myTubes.append(Tube(t))
    
    return Board(myTubes)

#Terminal based game :P
myGame = load_game(1)
print("Water Sort:", myGame.gameState())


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