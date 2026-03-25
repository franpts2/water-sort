from pathlib import Path
import pygame
from game.levels import LevelParser
from game.state import Board, Tube
from ui.select import draw_difficulty_screen, draw_levels_screen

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

# Level selection game loop
available_levels = [lvl for lvl in GAME_LEVELS.values() if lvl.difficulty == difficulty]

pygame.display.set_caption(f"Water Sort - Select Level ({difficulty})")
level_buttons = {}
level_button_text = {}

# Create level buttons dynamically
button_width = 100
button_height = 60
start_x = 50
start_y = 250
spacing = 120

for idx, level in enumerate(available_levels):
    level_num = idx + 1
    x = start_x + (idx * spacing)
    level_buttons[level_num] = pygame.Rect(x, start_y, button_width, button_height)
    level_button_text[level_num] = font.render(str(level_num), True, (255, 255, 255))

level_title = title_font.render(f"Select Level ({difficulty})", True, (0, 0, 0))
level_title_rect = level_title.get_rect(center=(400, 100))

# game loop for level selection
level_num = None
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit(0)
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = event.pos
            for lvl_num, rect in level_buttons.items():
                if rect.collidepoint(mouse_pos):
                    level_num = lvl_num
                    running = False
    
    draw_levels_screen(screen, level_buttons, level_button_text, level_title, level_title_rect)
    clock.tick(60)

# Get selected level
selected_level = available_levels[level_num - 1]
selected_level_id = selected_level.id
start_data = selected_level.start


print(f"Selected difficulty: {difficulty}")
print(f"Selected level: {level_num}")
print(f"Start: {start_data}")


myGame = loadGame(selected_level_id)