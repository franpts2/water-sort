import pygame
from .colors import PURPLE, CREAM
from pathlib import Path

SCREEN_MID_X = 640 

def setup_initial_screen():
    pygame.display.set_caption("Water Sort")
    
    # font setup (after pygame is initialized)
    font_path = str(Path(__file__).parent.parent.parent / "data" / "fonts" / "SingleDay-Regular.ttf")
    
    # logo setup
    logo_path = str(Path(__file__).parent.parent.parent / "data" / "logo.png")
    logo = pygame.image.load(logo_path)
    logo_rect = logo.get_rect(center=(SCREEN_MID_X, 280))
    
    # button font
    button_font = pygame.font.Font(font_path, 48)
    subtitle_font = pygame.font.Font(font_path, 56)
    icon_font = pygame.font.Font(font_path, 48)
    
    # subtitle
    subtitle = subtitle_font.render("PLAY AS:", True, CREAM)
    subtitle_rect = subtitle.get_rect(center=(SCREEN_MID_X, 536))
    
    # play mode buttons (AI and HUMAN)
    button_width, button_height = 345, 90
    spacing = 35
    total_width = button_width * 2 + spacing
    x_modebtns, y_modebtns = (1280 - total_width) // 2, 618
    ai_button = pygame.Rect(x_modebtns, y_modebtns, button_width, button_height)
    human_button = pygame.Rect(x_modebtns + button_width + spacing, y_modebtns, button_width, button_height)
    
    ai_text = button_font.render("AI", True, PURPLE)
    ai_text_rect = ai_text.get_rect(center=ai_button.center)
    
    human_text = button_font.render("HUMAN", True, PURPLE)
    human_text_rect = human_text.get_rect(center=human_button.center)
    
    # top right buttons (help and close)
    icon_button_size = 60
    x_toprightbtns = 40
    help_button = pygame.Rect(1280 - (128+60), x_toprightbtns, icon_button_size, icon_button_size)
    close_button = pygame.Rect(1280 - (48+60), x_toprightbtns, icon_button_size, icon_button_size)
    
    help_text = icon_font.render("?", True, PURPLE)
    help_text_rect = help_text.get_rect(center=help_button.center)
    
    close_text = icon_font.render("X", True, CREAM)
    close_text_rect = close_text.get_rect(center=close_button.center)
    
    buttons = {
        "ai": ai_button,
        "human": human_button,
        "help": help_button,
        "close": close_button
    }
    
    button_texts = {
        "ai": (ai_text, ai_text_rect),
        "human": (human_text, human_text_rect),
        "help": (help_text, help_text_rect),
        "close": (close_text, close_text_rect)
    }
    
    return subtitle, subtitle_rect, buttons, button_texts, logo, logo_rect


def draw_initial_screen(screen, subtitle, subtitle_rect, buttons, button_texts, logo, logo_rect):
    screen.fill(PURPLE)
    
    # border around screen
    border_width = 5
    pygame.draw.rect(screen, CREAM, screen.get_rect(), border_width)
    
    # logo
    screen.blit(logo, logo_rect)
    
    # subtitle
    screen.blit(subtitle, subtitle_rect)
    
    # all buttons
    for button_key, rect in buttons.items():
        if button_key != "close":  # Don't draw border for close button
            border_radius = 50 if button_key in ("ai", "human") else 20
            pygame.draw.rect(screen, CREAM, rect, border_radius=border_radius)
        text, text_rect = button_texts[button_key]
        screen.blit(text, text_rect)
    
    pygame.display.flip()


def handle_initial_screen_input(event, buttons):
    if event.type == pygame.MOUSEBUTTONDOWN:
        mouse_pos = event.pos
        if buttons["ai"].collidepoint(mouse_pos):
            return "ai"
        elif buttons["human"].collidepoint(mouse_pos):
            return "human"
        elif buttons["help"].collidepoint(mouse_pos):
            return "help"
        elif buttons["close"].collidepoint(mouse_pos):
            return "close"
    return None
