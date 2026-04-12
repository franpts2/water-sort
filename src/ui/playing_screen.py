import pygame
from constants import FONT_PATH, SCREEN_WIDTH, BORDER_WIDTH
from ui.colors import PURPLE, CREAM
from ui.screens_utils import (
    create_back_button,
    create_hint_button,
    create_reset_button,
    ICON_BUTTON_BORDER_RADIUS,
    HINT_BUTTON_BORDER_RADIUS,
)
from ui.draw_tube import compute_tube_positions, draw_tube_liquid, draw_tube_outline, get_tube_size, SELECT_LIFT

def setup_playing_screen(level_num, play_mode=None):
    pygame.display.set_caption(f"Water Sort - Level {level_num}")

    title_font = pygame.font.Font(FONT_PATH, 56)
    title = title_font.render(f"LEVEL {level_num}", True, CREAM)
    title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 80))

    back_button, back_text = create_back_button(spacing_from_left=30)
    if play_mode == "human":
        reset_button, reset_text = create_reset_button(spacing_from_left=back_button.right + 20)
        hint_button, hint_text = create_hint_button(spacing_from_right=30)

    back_text_rect = back_text.get_rect(center=back_button.center)

    buttons = {"back": back_button}
    button_texts = {"back": (back_text, back_text_rect)}

    # Add hint button for human mode
    if play_mode == "human":
        reset_text_rect = reset_text.get_rect(center=reset_button.center)
        hint_text_rect = hint_text.get_rect(center=hint_button.center)
        buttons["reset"] = reset_button
        buttons["hint"] = hint_button
        button_texts["reset"] = (reset_text, reset_text_rect)
        button_texts["hint"] = (hint_text, hint_text_rect)

    return title, title_rect, buttons, button_texts


def draw_playing_screen(screen, board, title, title_rect, buttons, button_texts, selected_tube_idx=None):
    screen.fill(PURPLE)

    # draw surrounding border 
    pygame.draw.rect(screen, CREAM, screen.get_rect(), BORDER_WIDTH)

    # Header
    screen.blit(title, title_rect)

    # Draw back button text (no background)
    back_text, back_text_rect = button_texts["back"]
    screen.blit(back_text, back_text_rect)

    # Draw reset button with cream background (if present)
    if "reset" in buttons and "reset" in button_texts:
        pygame.draw.rect(screen, CREAM, buttons["reset"], border_radius=30)
        reset_text, reset_text_rect = button_texts["reset"]
        screen.blit(reset_text, reset_text_rect)

    # Draw hint button with cream background (if present)
    if "hint" in buttons and "hint" in button_texts:
        pygame.draw.rect(screen, CREAM, buttons["hint"], border_radius=HINT_BUTTON_BORDER_RADIUS)
        hint_text, hint_text_rect = button_texts["hint"]
        screen.blit(hint_text, hint_text_rect)

    # Tubes board
    tube_positions = compute_tube_positions(len(board.tubes))
    tube_size = get_tube_size(len(board.tubes))
    for idx, tube in enumerate(board.tubes):
        tx, ty = tube_positions[idx]
        if idx == selected_tube_idx:
            ty -= SELECT_LIFT * tube_size
        draw_tube_liquid(screen, tx, ty, tube.content, tube_size)
        draw_tube_outline(screen, tx, ty, tube_size, tube.isLocked)

    pygame.display.flip()


def handle_playing_input(event, buttons):
    if event.type == pygame.MOUSEBUTTONDOWN:
        if buttons["back"].collidepoint(event.pos):
            return "back"
        if "reset" in buttons and buttons["reset"].collidepoint(event.pos):
            return "reset"
        if "hint" in buttons and buttons["hint"].collidepoint(event.pos):
            return "hint"

    if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
        return "back"

    return None
