import pygame


def draw_difficulty_screen(screen, buttons, button_text, title, title_rect):
    """Render the difficulty selection screen"""
    screen.fill((245, 173, 100))
    
    # Draw title
    screen.blit(title, title_rect)
    
    # Draw buttons
    for difficulty, rect in buttons.items():
        pygame.draw.rect(screen, (100, 100, 100), rect)
        pygame.draw.rect(screen, (255, 255, 255), rect, 2)
        text_rect = button_text[difficulty].get_rect(center=rect.center)
        screen.blit(button_text[difficulty], text_rect)
    
    pygame.display.flip()


def draw_levels_screen(screen, buttons, button_text, title, title_rect):
    """Render the levels selection screen"""
    screen.fill((245, 173, 100))
    
    # Draw title
    screen.blit(title, title_rect)
    
    # Draw buttons
    for level_num, rect in buttons.items():
        pygame.draw.rect(screen, (100, 100, 100), rect)
        pygame.draw.rect(screen, (255, 255, 255), rect, 2)
        text_rect = button_text[level_num].get_rect(center=rect.center)
        screen.blit(button_text[level_num], text_rect)
    
    pygame.display.flip()