import pygame
from .colors import PURPLE, CREAM
from .screens_utils import draw_ui_screen, handle_button_input, format_button_texts, create_back_button, ICON_BUTTON_BORDER_RADIUS
from pathlib import Path
from constants import FONT_PATH, SCREEN_MID_X, MENU_TITLE_Y, BORDER_WIDTH

# Level Selector Screen
LEVEL_BUTTON_WIDTH = 100
LEVEL_BUTTON_HEIGHT = 100
LEVEL_BUTTON_SPACING = 166  # button_width (100) + actual spacing (66)

def setup_levels_screen(available_levels):
    pygame.display.set_caption(f"Water Sort")
    
    # font setup
    font_size = 64
    font = pygame.font.Font(FONT_PATH, font_size)
    
    level_buttons = {}
    level_button_text = {}
    
    # create back button (top left)
    back_button, back_text = create_back_button(spacing_from_left=30)
    level_buttons["back"] = back_button
    level_button_text["back"] = back_text
    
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
    level_title_rect = level_title.get_rect(center=(SCREEN_MID_X, MENU_TITLE_Y))
    
    return level_buttons, level_button_text, level_title, level_title_rect


def draw_levels_screen(screen, buttons, button_text, title, title_rect):
    button_texts = format_button_texts(button_text, buttons)
    
    screen.fill(PURPLE)
    
    # draw border
    pygame.draw.rect(screen, CREAM, screen.get_rect(), BORDER_WIDTH)
    
    # draw title
    screen.blit(title, title_rect)
    
    # draw buttons
    for button_key, rect in buttons.items():
        if button_key == "back":
            # draw back button without border
            pass
        else:
            # draw level buttons with standard border radius
            pygame.draw.rect(screen, CREAM, rect, border_radius=20)
        
        # draw text
        text, text_rect = button_texts[button_key]
        screen.blit(text, text_rect)
    
    pygame.display.flip()


def handle_levels_input(event, buttons):
    result = handle_button_input(event, buttons)
    if result == "back":
        return "back"
    return result
