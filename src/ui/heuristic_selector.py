import pygame
from .colors import PURPLE, CREAM
from .screens_utils import handle_button_input, format_button_texts, create_help_button, create_back_button, ICON_BUTTON_BORDER_RADIUS
from constants import FONT_PATH, SCREEN_WIDTH, SCREEN_MID_X, MENU_TITLE_Y, BORDER_WIDTH

HEURISTIC_BUTTON_WIDTH = 280
HEURISTIC_BUTTON_HEIGHT = 80
HEURISTIC_BUTTON_SPACING = 80

HEURISTICS = [
    "SIMPLE",
    "ADVANCED"
]

HEURISTIC_FORMULAS = {
    "SIMPLE": "COST = (10 * Remaining Completed) + (1 * Remaining Pure)",
    "ADVANCED": "COST = (100 * Remaining Completed) + (10 * Remaining Pure)\n+ (1 * Extra Color Blocks) + (5 * Trapped)"
}


def setup_heuristic_screen():
    pygame.display.set_caption("Choose Heuristic")
    
    # font setup
    title_font = pygame.font.Font(FONT_PATH, 48)
    button_font = pygame.font.Font(FONT_PATH, 36)
    formula_font = pygame.font.Font(FONT_PATH, 30)
    
    heuristic_buttons = {}
    heuristic_button_text = {}
    formula_texts = {}
    
    # create title
    title = title_font.render("CHOOSE HEURISTIC FOR ALGORITHM:", True, CREAM)
    title_rect = title.get_rect(center=(SCREEN_MID_X, 183))
    
    # create back button (top left)
    back_button, back_text = create_back_button(spacing_from_left=30)
    heuristic_buttons["back"] = back_button
    heuristic_button_text["back"] = back_text
    
    # create help button (top right)
    help_button, help_text = create_help_button(spacing_from_right=48)
    heuristic_buttons["help"] = help_button
    heuristic_button_text["help"] = help_text
    
    # calculate formula widths
    formula_widths = {}
    for heuristic in HEURISTICS:
        formula = HEURISTIC_FORMULAS[heuristic]
        formula_lines = formula.split('\n')
        line_texts = [formula_font.render(line, True, CREAM) for line in formula_lines]
        max_width = max([line.get_width() for line in line_texts])
        formula_widths[heuristic] = max_width + 20
    
    # calculate total width needed for button + spacing + formula
    max_formula_width = max(formula_widths.values())
    total_width = HEURISTIC_BUTTON_WIDTH + 60 + max_formula_width
    start_x = (SCREEN_WIDTH - total_width) // 2
    start_y = 326
    
    for idx, heuristic in enumerate(HEURISTICS):
        y = start_y + (idx * (HEURISTIC_BUTTON_HEIGHT + HEURISTIC_BUTTON_SPACING))
        
        # button position (left side)
        heuristic_buttons[heuristic] = pygame.Rect(start_x, y, HEURISTIC_BUTTON_WIDTH, HEURISTIC_BUTTON_HEIGHT)
        
        # render button text
        button_text = button_font.render(heuristic, True, PURPLE)
        heuristic_button_text[heuristic] = button_text
        
        # render formula text (right side of button)
        formula = HEURISTIC_FORMULAS[heuristic]
        formula_lines = formula.split('\n')
        
        # calculate formula surface size
        line_texts = [formula_font.render(line, True, CREAM) for line in formula_lines]
        max_width = max([line.get_width() for line in line_texts])
        total_height = sum([line.get_height() for line in line_texts]) + (len(line_texts) - 1) * 5
        
        formula_surface = pygame.Surface((max_width + 20, total_height + 10), pygame.SRCALPHA)
        formula_surface.fill((0, 0, 0, 0))
        
        y_offset = 5
        for line_text in line_texts:
            formula_surface.blit(line_text, (10, y_offset))
            y_offset += line_text.get_height() + 5
        
        # position formula to the right of button
        formula_rect = formula_surface.get_rect(
            left=start_x + HEURISTIC_BUTTON_WIDTH + 60,
            centery=heuristic_buttons[heuristic].centery
        )
        formula_texts[heuristic] = (formula_surface, formula_rect)
    
    return heuristic_buttons, heuristic_button_text, formula_texts, title, title_rect


def draw_heuristic_screen(screen, buttons, button_text, formula_texts, title, title_rect):
    screen.fill(PURPLE)
    
    # draw border
    pygame.draw.rect(screen, CREAM, screen.get_rect(), BORDER_WIDTH)
    
    # draw title
    screen.blit(title, title_rect)
    
    # format button texts
    button_texts = format_button_texts(button_text, buttons)
    
    # draw buttons
    for button_key, rect in buttons.items():
        if button_key == "help":
            # draw help button with border
            pygame.draw.rect(screen, CREAM, rect, border_radius=ICON_BUTTON_BORDER_RADIUS)
        elif button_key == "back":
            # draw back button without border
            pass
        else:
            # draw heuristic buttons
            pygame.draw.rect(screen, CREAM, rect, border_radius=40)
        
        # draw button text
        text, text_rect = button_texts[button_key]
        screen.blit(text, text_rect)
    
    # draw formulas to the right of buttons
    for heuristic, (formula_surface, formula_rect) in formula_texts.items():
        screen.blit(formula_surface, formula_rect)
    
    pygame.display.flip()


def handle_heuristic_input(event, buttons):
    result = handle_button_input(event, buttons)
    if result in ("back", "help"):
        return result
    return result
