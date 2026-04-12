import pygame
from .colors import PURPLE, CREAM
from .screens_utils import draw_ui_screen, handle_button_input, format_button_texts, create_back_button, create_help_button, ICON_BUTTON_BORDER_RADIUS
from constants import FONT_PATH, SCREEN_WIDTH, SCREEN_MID_X, MENU_TITLE_Y, BORDER_WIDTH

ALGORITHM_BUTTON_WIDTH = 280
ALGORITHM_BUTTON_HEIGHT = 80
ALGORITHM_BUTTON_SPACING = 40

ALGORITHMS = [
    "DFS",
    "BFS",
    "ITERATIVE\nDEEPENING",
    "GREEDY",
    "A*",
    "WEIGHTED A*",
    "IDA*",
    "SMA*",
    "UNIFORM COST\nSEARCH"
]

def _render_multiline_text(font, text, color, max_width):
    lines = text.split('\n')
    rendered_lines = [font.render(line, True, color) for line in lines]
    
    max_line_width = max([line.get_width() for line in rendered_lines])
    total_height = sum([line.get_height() for line in rendered_lines])
    
    surface = pygame.Surface((max_line_width, total_height), pygame.SRCALPHA)
    surface.fill((0, 0, 0, 0))
    
    y_offset = 0
    for line in rendered_lines:
        x_offset = (max_line_width - line.get_width()) // 2
        surface.blit(line, (x_offset, y_offset))
        y_offset += line.get_height()
    
    return surface


def setup_algorithm_screen():
    pygame.display.set_caption("Choose Algorithm")
    
    # font setup
    title_font = pygame.font.Font(FONT_PATH, 56)
    button_font = pygame.font.Font(FONT_PATH, 30)
    
    algorithm_buttons = {}
    algorithm_button_text = {}
    
    # create title
    title = title_font.render("PICK YOUR ALGORITHM:", True, CREAM)
    title_rect = title.get_rect(center=(SCREEN_MID_X, MENU_TITLE_Y))
    
    # create back button (top left)
    back_button, back_text = create_back_button(spacing_from_left=30)
    algorithm_buttons["back"] = back_button
    algorithm_button_text["back"] = back_text

    # create help button (top right)
    help_button, help_text = create_help_button(spacing_from_right=30)
    algorithm_buttons["help"] = help_button
    algorithm_button_text["help"] = help_text
    
    # calculate starting x for first two rows (2 buttons per row)
    two_col_width = ALGORITHM_BUTTON_WIDTH * 2 + ALGORITHM_BUTTON_SPACING
    start_x_two_cols = (SCREEN_WIDTH - two_col_width) // 2
    
    start_y = 200
    
    # Rows 1-4: 2 buttons each
    for idx, algo in enumerate(ALGORITHMS[:8]):
        row = idx // 2
        col = idx % 2
        x = start_x_two_cols + (col * (ALGORITHM_BUTTON_WIDTH + ALGORITHM_BUTTON_SPACING))
        y = start_y + (row * (ALGORITHM_BUTTON_HEIGHT + ALGORITHM_BUTTON_SPACING))
        algorithm_buttons[algo] = pygame.Rect(x, y, ALGORITHM_BUTTON_WIDTH, ALGORITHM_BUTTON_HEIGHT)
        
        # render multi-line text
        algorithm_button_text[algo] = _render_multiline_text(button_font, algo, PURPLE, ALGORITHM_BUTTON_WIDTH)
    
    # last button (centered)
    last_algo = ALGORITHMS[8]
    last_x = SCREEN_MID_X - ALGORITHM_BUTTON_WIDTH // 2
    last_y = start_y + (4 * (ALGORITHM_BUTTON_HEIGHT + ALGORITHM_BUTTON_SPACING))
    algorithm_buttons[last_algo] = pygame.Rect(last_x, last_y, ALGORITHM_BUTTON_WIDTH, ALGORITHM_BUTTON_HEIGHT)
    algorithm_button_text[last_algo] = _render_multiline_text(button_font, last_algo, PURPLE, ALGORITHM_BUTTON_WIDTH)
    
    return algorithm_buttons, algorithm_button_text, title, title_rect


def draw_algorithm_screen(screen, buttons, button_text, title, title_rect):
    button_texts = format_button_texts(button_text, buttons)
    
    screen.fill(PURPLE)
    
    # draw border
    pygame.draw.rect(screen, CREAM, screen.get_rect(), BORDER_WIDTH)
    
    # draw title
    screen.blit(title, title_rect)
    
    # draw buttons
    for button_key, rect in buttons.items():
        if button_key == "back":
            # draw back button without border
            pass
        elif button_key == "help":
            pygame.draw.rect(screen, CREAM, rect, border_radius=ICON_BUTTON_BORDER_RADIUS)
        else:
            # draw algorithm buttons with standard border radius
            pygame.draw.rect(screen, CREAM, rect, border_radius=40)
        
        # draw text
        text, text_rect = button_texts[button_key]
        screen.blit(text, text_rect)
    
    pygame.display.flip()


def handle_algorithm_input(event, buttons):
    result = handle_button_input(event, buttons)
    if result == "back":
        return "back"
    if result == "help":
        return "algos_overview"
    return result
