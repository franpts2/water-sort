import pygame


def setup_levels_screen(available_levels, difficulty):
    pygame.display.set_caption(f"Water Sort - Select Level ({difficulty})")
    
    level_buttons = {}
    level_button_text = {}
    
    # Create level buttons dynamically
    button_width, button_height = 100, 60
    start_x, start_y = 50, 250
    spacing = 120
    
    font = pygame.font.Font(None, 36)
    for idx, _ in enumerate(available_levels):
        level_num = idx + 1
        x = start_x + (idx * spacing)
        level_buttons[level_num] = pygame.Rect(x, start_y, button_width, button_height)
        level_button_text[level_num] = font.render(str(level_num), True, (255, 255, 255))
    
    title_font = pygame.font.Font(None, 48)
    level_title = title_font.render(f"Select Level ({difficulty})", True, (0, 0, 0))
    level_title_rect = level_title.get_rect(center=(400, 100))
    
    return level_buttons, level_button_text, level_title, level_title_rect


def draw_levels_screen(screen, buttons, button_text, title, title_rect):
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


def handle_levels_input(event, buttons):
    if event.type == pygame.MOUSEBUTTONDOWN:
        mouse_pos = event.pos
        for level_num, rect in buttons.items():
            if rect.collidepoint(mouse_pos):
                return level_num
    return None
