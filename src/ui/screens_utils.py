import pygame
from .colors import PURPLE, CREAM
from constants import BORDER_WIDTH, FONT_PATH, SCREEN_WIDTH
from pathlib import Path

ICON_BUTTON_SIZE = 60
ICON_BUTTON_Y = 40
ICON_BUTTON_BORDER_RADIUS = 20
RESET_BUTTON_WIDTH = 140
RESET_BUTTON_HEIGHT = 60
RESET_BUTTON_BORDER_RADIUS = 30


def create_back_button(spacing_from_left=30):
    icon_font = pygame.font.Font(FONT_PATH, 48)
    back_button = pygame.Rect(spacing_from_left, ICON_BUTTON_Y, ICON_BUTTON_SIZE, ICON_BUTTON_SIZE)
    back_text = icon_font.render("<", True, CREAM)
    return back_button, back_text


def create_help_button(spacing_from_right=30):
    icon_font = pygame.font.Font(FONT_PATH, 48)
    help_button = pygame.Rect(SCREEN_WIDTH - ICON_BUTTON_SIZE - spacing_from_right, ICON_BUTTON_Y, ICON_BUTTON_SIZE, ICON_BUTTON_SIZE)
    help_text = icon_font.render("?", True, PURPLE)
    return help_button, help_text


def create_hint_button(spacing_from_right=30):
    hint_button = pygame.Rect(SCREEN_WIDTH - ICON_BUTTON_SIZE - spacing_from_right, ICON_BUTTON_Y, ICON_BUTTON_SIZE, ICON_BUTTON_SIZE)
    
    # Load SVG and convert to pygame surface
    svg_path = Path(__file__).parent.parent.parent / "data" / "lightbulb.svg"
    try:
        import io
        import cairosvg
        from PIL import Image
        
        # Render SVG to PNG in memory
        png_data = io.BytesIO()
        cairosvg.svg2png(url=str(svg_path), write_to=png_data)
        png_data.seek(0)
        
        # Load PNG with PIL and resize
        pil_image = Image.open(png_data)
        pil_image = pil_image.resize((ICON_BUTTON_SIZE - 10, ICON_BUTTON_SIZE - 10), Image.Resampling.LANCZOS)
        
        # Convert to pygame surface
        mode = pil_image.mode
        size = pil_image.size
        data = pil_image.tobytes()
        hint_text = pygame.image.fromstring(data, size, mode)
    except Exception as e:
        # Fallback to text if SVG loading fails
        icon_font = pygame.font.Font(FONT_PATH, 48)
        hint_text = icon_font.render("💡", True, PURPLE)
    
    return hint_button, hint_text


def create_reset_button(spacing_from_left=30):
    button_font = pygame.font.Font(FONT_PATH, 40)
    reset_button = pygame.Rect(spacing_from_left, ICON_BUTTON_Y, RESET_BUTTON_WIDTH, RESET_BUTTON_HEIGHT)
    reset_text = button_font.render("RESET", True, PURPLE)
    return reset_button, reset_text


def draw_ui_screen(screen, title, title_rect, buttons, button_texts, 
                   extra_elements=None, border_radius=40):
    
    screen.fill(PURPLE)
    
    # draw border
    pygame.draw.rect(screen, CREAM, screen.get_rect(), BORDER_WIDTH)
    
    # draw title
    screen.blit(title, title_rect)
    
    # draw extra elements
    if extra_elements:
        for element_surface, element_rect in extra_elements:
            screen.blit(element_surface, element_rect)
    
    # draw buttons
    for button_key, rect in buttons.items():
        if callable(border_radius):
            radius = border_radius(button_key)
        else:
            radius = border_radius
        
        # skip drawing border for certain buttons
        if button_key not in ("close", "back"):
            pygame.draw.rect(screen, CREAM, rect, border_radius=radius)
        
        # draw text
        text_data = button_texts[button_key]
        if isinstance(text_data, tuple):
            text, text_rect = text_data
        else:
            text = text_data
            text_rect = text.get_rect(center=rect.center)
        
        screen.blit(text, text_rect)
    
    pygame.display.flip()


# convert button_text surfaces to (text, text_rect) tuples.
def format_button_texts(button_text, buttons):
    button_texts = {}
    for key, text in button_text.items():
        text_rect = text.get_rect(center=buttons[key].center)
        button_texts[key] = (text, text_rect)
    return button_texts


def handle_button_input(event, buttons):
    if event.type == pygame.MOUSEBUTTONDOWN:
        mouse_pos = event.pos
        for button_key, rect in buttons.items():
            if rect.collidepoint(mouse_pos):
                return button_key
    return None
