import pygame


def setup_difficulty_screen():
    pygame.display.set_caption("Water Sort - Select Difficulty")
    
    # button setup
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
    
    return buttons, button_text, title, title_rect


def draw_difficulty_screen(screen, buttons, button_text, title, title_rect):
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


def handle_difficulty_input(event, buttons):
    if event.type == pygame.MOUSEBUTTONDOWN:
        mouse_pos = event.pos
        for difficulty, rect in buttons.items():
            if rect.collidepoint(mouse_pos):
                return difficulty
    return None