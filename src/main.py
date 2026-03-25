from pathlib import Path
from src.game.levels import LevelParser
from src.game.state import Board, Tube

# Parse the level file
_parser = LevelParser(Path(__file__).parent.parent / "data" / "levels.json")
GAME_LEVELS = _parser.parse()

#import pygame

# returns a Board object (containing tubes)
def loadGame(level):
    tupData = GAME_LEVELS[level].start

    myTubes = []

    for t in tupData:
        myTubes.append(Tube(t))
    
    return Board(myTubes)

# command line interface (temporary)
print("\n=== Water Sort Puzzle Game ===\n")
print("Available difficulties: easy, medium, hard")
difficulty = input("Choose difficulty: ").lower().strip()

if difficulty not in ["easy", "medium", "hard"]:
    print("Invalid difficulty!")
    exit(1)

level_num = input(f"Choose level (1-5): ").strip()

try:
    level_num = int(level_num)
except ValueError:
    print("Invalid level number!")
    exit(1)

# Find the level with the selected difficulty
available_levels = [lvl for lvl in GAME_LEVELS.values() if lvl.difficulty == difficulty]
if level_num < 1 or level_num > len(available_levels):
    print(f"Invalid level! Available levels for {difficulty}: 1-{len(available_levels)}")
    exit(1)

selected_level_id = available_levels[level_num - 1].id

# Load and display the game
myGame = loadGame(selected_level_id)
print(f"\nLoaded Level {level_num} ({difficulty})")
print("Water Sort:", myGame.gameState())
print("Is solved?:", myGame.isSolved())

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