import pygame
from .colors import PURPLE, CREAM
from pathlib import Path


def setup_levels_screen(available_levels):
    pygame.display.set_caption(f"Water Sort")
    
    # Font setup (after pygame is initialized)
    font_path = str(Path(__file__).parent.parent.parent / "data" / "fonts" / "SingleDay-Regular.ttf")
    font_size = 64
    font = pygame.font.Font(font_path, font_size)
    
    level_buttons = {}
    level_button_text = {}
    
    # Create level buttons in 3 rows x 5 columns
    button_width, button_height = 100, 60
    start_x, start_y = 200, 200
    spacing = 200
    vertical_spacing = 120
    
    for idx, _ in enumerate(available_levels):
        level_num = idx + 1
        col = idx % 5
        row = idx // 5
        x = start_x + (col * spacing)
        y = start_y + (row * vertical_spacing)
        level_buttons[level_num] = pygame.Rect(x, y, button_width, button_height)
        level_button_text[level_num] = font.render(str(level_num), True, CREAM)
        
    screen_mid_x = 640
    
    level_title = font.render(f"CHOOSE LEVEL:", True, CREAM)
    level_title_rect = level_title.get_rect(center=(screen_mid_x, 108))
    
    return level_buttons, level_button_text, level_title, level_title_rect


def draw_levels_screen(screen, buttons, button_text, title, title_rect):
    screen.fill(PURPLE)
    
    # Draw CREAM border around screen
    border_width = 5
    pygame.draw.rect(screen, CREAM, screen.get_rect(), border_width)
    
    # Draw title
    screen.blit(title, title_rect)
    
    # Draw buttons
    for level_num, rect in buttons.items():
        pygame.draw.rect(screen, (100,100,100), rect)
        pygame.draw.rect(screen, (255,255,255), rect, 2)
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
