from pathlib import Path
import pygame
from game.levels import LevelParser
from game.state import Board, Tube
from ui.select import draw_difficulty_screen

# Parse the level file
_parser = LevelParser(Path(__file__).parent.parent / "data" / "levels.json")
GAME_LEVELS = _parser.parse()

# Initialize pygame
pygame.init()


# returns a Board object (containing tubes)
def loadGame(level):
    tupData = GAME_LEVELS[level].start

    myTubes = []

    for t in tupData:
        myTubes.append(Tube(t))
    
    return Board(myTubes)

# command line interface (temporary)
print("\n=== Water Sort Puzzle Game ===\n")

# Difficulty selection game loop
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Water Sort - Select Difficulty")
clock = pygame.time.Clock()

# Button setup
button_width = 150
button_height = 60
button_y = 250

buttons = {
    "easy": pygame.Rect(100, button_y, button_width, button_height),
    "medium": pygame.Rect(325, button_y, button_width, button_height),
    "hard": pygame.Rect(550, button_y, button_width, button_height),
}

font = pygame.font.Font(None, 36)
button_text = {key: font.render(key.capitalize(), True, (255, 255, 255)) for key in buttons}
title_font = pygame.font.Font(None, 48)
title = title_font.render("Select Difficulty", True, (0, 0, 0))
title_rect = title.get_rect(center=(400, 100))

# Game loop for difficulty selection
difficulty = None
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit(0)
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = event.pos
            for diff, rect in buttons.items():
                if rect.collidepoint(mouse_pos):
                    difficulty = diff
                    running = False
    
    draw_difficulty_screen(screen, buttons, button_text, title, title_rect)
    clock.tick(60)

# CLI (temporary)
print(f"Selected difficulty: {difficulty}")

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