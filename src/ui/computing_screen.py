import pygame
from .colors import PURPLE, CREAM, GLASS
from .screens_utils import create_back_button
from constants import FONT_PATH, BORDER_WIDTH, SCREEN_WIDTH, SCREEN_HEIGHT

def setup_computing_screen():
    back_button, back_text = create_back_button()
    back_text_rect = back_text.get_rect(center=back_button.center)
    
    buttons = {
        "back": back_button
    }
    
    button_texts = {
        "back": (back_text, back_text_rect)
    }
    
    return buttons, button_texts

def draw_computing_screen(screen, buttons, button_texts, elapsed_time_seconds, start_time):
    screen.fill(PURPLE)
    
    # Draw border (same as other screens)
    pygame.draw.rect(screen, CREAM, screen.get_rect(), BORDER_WIDTH)
    
    # Draw back button
    for button_key, rect in buttons.items():
        text, text_rect = button_texts[button_key]
        screen.blit(text, text_rect)
    
    # Fonts using the same font path as other screens
    font_large = pygame.font.Font(FONT_PATH, 56)
    font_small = pygame.font.Font(FONT_PATH, 36)
    font_hint = pygame.font.Font(FONT_PATH, 24)
    
    # Main message
    message = font_large.render("Algorithm is computing", True, CREAM)
    message_rect = message.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 80))
    screen.blit(message, message_rect)
    
    # Second line
    message2 = font_large.render("the solution", True, CREAM)
    message2_rect = message2.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 20))
    screen.blit(message2, message2_rect)
    
    # Animated dots
    dot_animation = int((pygame.time.get_ticks() / 500) % 4)
    dots = "." * dot_animation
    dots_text = font_large.render(f"{dots}", True, CREAM)
    dots_rect = dots_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50))
    screen.blit(dots_text, dots_rect)
    
    # Time elapsed
    current_ticks = pygame.time.get_ticks()
    elapsed_ms = current_ticks - start_time
    elapsed_seconds = elapsed_ms / 1000
    
    time_text = font_small.render(f"Time elapsed: {elapsed_seconds:.1f}s", True, GLASS)
    time_rect = time_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 100))
    screen.blit(time_text, time_rect)
    
    # Hint text
    hint_text = font_hint.render("Please wait... This might take a while.", True, GLASS)
    hint_rect = hint_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 50))
    screen.blit(hint_text, hint_rect)
    
    pygame.display.flip()
