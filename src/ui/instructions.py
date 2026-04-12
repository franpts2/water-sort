import pygame
from .colors import PURPLE, CREAM
from .screens_utils import handle_button_input, create_back_button
from constants import FONT_PATH, SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_MID_X, BORDER_WIDTH

# Text content
GAME_OBJECTIVE_TEXT = [
    "GAME OBJECTIVE",
    "",
    "Your goal is to sort all the colored water into",
    "individual tubes so that each tube contains only",
    "one color.",
    "",
    "Pour water from one tube to another by selecting",
    "a source tube and a destination tube.",
    "",
    "You can only pour water if the destination tube",
    "has space and either is empty or contains the",
    "same color.",
    "",
    "Complete the puzzle by organizing all tubes to",
    "contain their assigned single color."
]

HUMAN_MODE_TEXT = [
    "HOW TO PLAY",
    "(HUMAN MODE)",
    "",
    "Click a tube to select it",
    "Click another tube to pour",
    "",
    "Use the Hint button",
    "(at the top right corner) if stuck",
    "",
    "Back button to return to level selection"
]

AI_MODE_TEXT = [
    "HOW TO PLAY",
    "(AI MODE)",
    "",
    "Select an algorithm and watch it as it",
    "solves the level for you!",
    "",
    "Click the '?' button in algorithm selection screen",
    "for more info."
]

TEXT_BOX_WIDTH = 400
TEXT_BOX_HEIGHT = 600
SECTION_SPACING_X = 200
SECTION_SPACING_Y = 30

TITLE_FONT_SIZE = 36
TEXT_FONT_SIZE = 28


def setup_instructions_screen():
    pygame.display.set_caption("How to Play")
    
    # font setup
    title_font = pygame.font.Font(FONT_PATH, TITLE_FONT_SIZE)
    text_font = pygame.font.Font(FONT_PATH, TEXT_FONT_SIZE)
    
    buttons = {}
    button_texts = {}
    text_sections = {}
    
    # create back button (top left)
    back_button, back_text = create_back_button(spacing_from_left=30)
    buttons["back"] = back_button
    button_texts["back"] = (back_text, back_text.get_rect(center=back_button.center))
    
    # calculate layout for 2 columns (left: objective, right: human + ai)
    total_width = TEXT_BOX_WIDTH * 2 + SECTION_SPACING_X
    start_x = (SCREEN_WIDTH - total_width) // 2
    start_y = 100
    
    # Left column: Game Objective
    objective_x = start_x
    objective_y = start_y
    
    # Right column: Human and AI modes stacked
    right_col_x = start_x + TEXT_BOX_WIDTH + SECTION_SPACING_X
    human_y = start_y
    ai_y = start_y + 370  # Offset for second section
    
    # Calculate the total height of the right column for centering
    # This is an estimation. A more accurate way would be to render text and get heights.
    human_section_height = (len(HUMAN_MODE_TEXT) * (TEXT_FONT_SIZE + 5)) 
    ai_section_height = (len(AI_MODE_TEXT) * (TEXT_FONT_SIZE + 5))
    right_col_height = (ai_y - human_y) + ai_section_height

    # Center the objective section vertically relative to the right column
    objective_y = start_y + (right_col_height / 2) - (len(GAME_OBJECTIVE_TEXT) * (TEXT_FONT_SIZE + 5) / 2)
    
    # render text sections
    sections = [
        ("objective", GAME_OBJECTIVE_TEXT, objective_x, objective_y),
        ("human", HUMAN_MODE_TEXT, right_col_x, human_y),
        ("ai", AI_MODE_TEXT, right_col_x, ai_y)
    ]
    
    for section_key, text_lines, x, y in sections:
        # render lines
        rendered_lines = []
        for line in text_lines:
            if line == "":
                rendered_lines.append((None, None))
            else:
                # Check if this is a section header
                if line.upper() in ["GAME OBJECTIVE", "HOW TO PLAY", "(HUMAN MODE)", "(AI MODE)"]:
                    color = CREAM
                    size = TITLE_FONT_SIZE
                    font = pygame.font.Font(FONT_PATH, size)
                else:
                    color = CREAM
                    size = TEXT_FONT_SIZE
                    font = pygame.font.Font(FONT_PATH, size)
                
                rendered_text = font.render(line, True, color)
                rendered_lines.append((rendered_text, None))
        
        text_sections[section_key] = {
            "x": x,
            "y": y,
            "lines": rendered_lines,
            "width": TEXT_BOX_WIDTH
        }
    
    return buttons, button_texts, text_sections


def draw_instructions_screen(screen, buttons, button_texts, text_sections):
    screen.fill(PURPLE)
    
    # draw border
    pygame.draw.rect(screen, CREAM, screen.get_rect(), BORDER_WIDTH)
    
    # draw back button text
    back_text, back_text_rect = button_texts["back"]
    screen.blit(back_text, back_text_rect)
    
    # draw text sections
    for section_key, section_data in text_sections.items():
        x = section_data["x"]
        y = section_data["y"]
        current_y = y
        
        for rendered_text, _ in section_data["lines"]:
            if rendered_text is None:
                # empty line for spacing
                current_y += 10
            else:
                # center text horizontally within the section width
                text_rect = rendered_text.get_rect()
                text_rect.centerx = x + section_data["width"] // 2
                text_rect.y = current_y
                screen.blit(rendered_text, text_rect)
                current_y += rendered_text.get_height() + 5
    
    pygame.display.flip()


def handle_instructions_input(event, buttons):
    return handle_button_input(event, buttons)