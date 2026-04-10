import pygame
from .colors import PURPLE, CREAM
from constants import BORDER_WIDTH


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
        if button_key not in ("close",):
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
