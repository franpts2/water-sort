import pygame
from .colors import PURPLE, CREAM
from pathlib import Path
from ..constants import SCREEN_MID_X, BORDER_WIDTH

# Initial Screen
LOGO_Y = 280
SUBTITLE_Y = 536

# Mode Buttons (AI and HUMAN)
MODE_BUTTON_WIDTH = 345
MODE_BUTTON_HEIGHT = 90
MODE_BUTTON_SPACING = 35
MODE_BUTTON_Y = 618
MODE_BUTTON_BORDER_RADIUS = 50

# Icon Buttons (Help and Close)
ICON_BUTTON_SIZE = 60
ICON_BUTTON_Y = 40
ICON_BUTTON_BORDER_RADIUS = 20 

def setup_initial_screen():
    pygame.display.set_caption("Water Sort")
    
    # font setup (after pygame is initialized)
    font_path = str(Path(__file__).parent.parent.parent / "data" / "fonts" / "SingleDay-Regular.ttf")
    
    # logo setup
    logo_path = str(Path(__file__).parent.parent.parent / "data" / "logo.png")
    logo = pygame.image.load(logo_path)
    logo_rect = logo.get_rect(center=(SCREEN_MID_X, LOGO_Y))
    
    # button font
    button_font = pygame.font.Font(font_path, 48)
    subtitle_font = pygame.font.Font(font_path, 56)
    icon_font = pygame.font.Font(font_path, 48)
    
    # subtitle
    subtitle = subtitle_font.render("PLAY AS:", True, CREAM)
    subtitle_rect = subtitle.get_rect(center=(SCREEN_MID_X, SUBTITLE_Y))
    
    # play mode buttons (AI and HUMAN)
    total_width = MODE_BUTTON_WIDTH * 2 + MODE_BUTTON_SPACING
    x_modebtns = (1280 - total_width) // 2
    ai_button = pygame.Rect(x_modebtns, MODE_BUTTON_Y, MODE_BUTTON_WIDTH, MODE_BUTTON_HEIGHT)
    human_button = pygame.Rect(x_modebtns + MODE_BUTTON_WIDTH + MODE_BUTTON_SPACING, MODE_BUTTON_Y, MODE_BUTTON_WIDTH, MODE_BUTTON_HEIGHT)
    
    ai_text = button_font.render("AI", True, PURPLE)
    ai_text_rect = ai_text.get_rect(center=ai_button.center)
    
    human_text = button_font.render("HUMAN", True, PURPLE)
    human_text_rect = human_text.get_rect(center=human_button.center)
    
    # top right buttons (help and close)
    help_button = pygame.Rect(1280 - (128+ICON_BUTTON_SIZE), ICON_BUTTON_Y, ICON_BUTTON_SIZE, ICON_BUTTON_SIZE)
    close_button = pygame.Rect(1280 - (48+ICON_BUTTON_SIZE), ICON_BUTTON_Y, ICON_BUTTON_SIZE, ICON_BUTTON_SIZE)
    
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
    pygame.draw.rect(screen, CREAM, screen.get_rect(), BORDER_WIDTH)
    
    # logo
    screen.blit(logo, logo_rect)
    
    # subtitle
    screen.blit(subtitle, subtitle_rect)
    
    # all buttons
    for button_key, rect in buttons.items():
        if button_key != "close":  # Don't draw border for close button
            border_radius = MODE_BUTTON_BORDER_RADIUS if button_key in ("ai", "human") else ICON_BUTTON_BORDER_RADIUS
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
