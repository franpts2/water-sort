import pygame
from .colors import PURPLE, CREAM
from pathlib import Path
from ..constants import SCREEN_MID_X, BORDER_WIDTH

# Level Selector Screen
LEVEL_BUTTON_WIDTH = 100
LEVEL_BUTTON_HEIGHT = 100
LEVEL_BUTTON_SPACING = 166  # button_width (100) + actual spacing (66)
LEVEL_TITLE_Y = 108

def setup_levels_screen(available_levels):
    pygame.display.set_caption(f"Water Sort")
    
    # font setup
    font_path = str(Path(__file__).parent.parent.parent / "data" / "fonts" / "SingleDay-Regular.ttf")
    font_size = 64
    font = pygame.font.Font(font_path, font_size)
    
    level_buttons = {}
    level_button_text = {}
    
    # level buttons in 3 rows x 5 columns
    start_x, start_y = 258, 200
    
    for idx, _ in enumerate(available_levels):
        level_num = idx + 1
        col = idx % 5
        row = idx // 5
        x = start_x + (col * LEVEL_BUTTON_SPACING)
        y = start_y + (row * LEVEL_BUTTON_SPACING)
        level_buttons[level_num] = pygame.Rect(x, y, LEVEL_BUTTON_WIDTH, LEVEL_BUTTON_HEIGHT)
        level_button_text[level_num] = font.render(str(level_num), True, PURPLE)
    
    level_title = font.render(f"CHOOSE LEVEL:", True, CREAM)
    level_title_rect = level_title.get_rect(center=(SCREEN_MID_X, LEVEL_TITLE_Y))
    
    return level_buttons, level_button_text, level_title, level_title_rect


def draw_levels_screen(screen, buttons, button_text, title, title_rect):
    screen.fill(PURPLE)
    
    # Draw CREAM border around screen
    pygame.draw.rect(screen, CREAM, screen.get_rect(), BORDER_WIDTH)
    
    # Draw title
    screen.blit(title, title_rect)
    
    # Draw buttons
    for level_num, rect in buttons.items():
        pygame.draw.rect(screen, CREAM, rect, border_radius=20)
        text_rect = button_text[level_num].get_rect(center=rect.center)
        screen.blit(button_text[level_num], text_rect)
    
    pygame.display.flip()


def handle_levels_input(event, buttons):
    if event.type == pygame.MOUSEBUTTONDOWN:
        mouse_pos = event.pos
        for level_num, rect in buttons.items():
            if rect.collidepoint(mouse_pos):
                return level_num
    return None
