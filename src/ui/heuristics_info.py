import pygame
from .colors import PURPLE, CREAM
from .screens_utils import handle_button_input, create_back_button
from .draw_tube import draw_tube_outline, draw_tube_liquid
from constants import FONT_PATH, SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_MID_X, BORDER_WIDTH

# Heuristic parameters sections
HEURISTICS_INFO = {
    "COMPLETED TUBES": "A tube is complete if\nit is full and only\nhas one color",
    "PURE TUBES": "A tube is pure if it\nonly has one color",
    "COLOR BLOCKS": "A color block is an\nuninterrupted color\n(ex: 3 blocks)",
    "TRAPPED COLORS": "A color is trapped if\nit is below another\ncolor (ex: blue)"
}

# Tube configurations for each heuristic (using color IDs 1-6)
TUBE_CONFIGS = {
    "COMPLETED TUBES": [1,1,1,1],  # Yellow + Purple
    "PURE TUBES": [4, 4],        # Green + Purple
    "COLOR BLOCKS": [6, 3, 3, 6],   # Red + Red + Purple
    "TRAPPED COLORS": [5, 5, 5, 2]     # Blue + Pink
}

SECTION_WIDTH = 400
SECTION_HEIGHT = 280
SECTION_SPACING_X = 100
SECTION_SPACING_Y = 20

TITLE_FONT_SIZE = 48
SECTION_TITLE_FONT_SIZE = 36
DESCRIPTION_FONT_SIZE = 28


def setup_heuristics_info_screen():
    pygame.display.set_caption("Heuristics Parameters")
    
    # font setup
    title_font = pygame.font.Font(FONT_PATH, TITLE_FONT_SIZE)
    section_title_font = pygame.font.Font(FONT_PATH, SECTION_TITLE_FONT_SIZE)
    description_font = pygame.font.Font(FONT_PATH, DESCRIPTION_FONT_SIZE)
    
    buttons = {}
    button_texts = {}
    sections = {}
    
    # create title
    title = title_font.render("HEURISTICS' PARAMETERS", True, CREAM)
    title_rect = title.get_rect(center=(SCREEN_MID_X, 80))
    
    # create back button (top left)
    back_button, back_text = create_back_button(spacing_from_left=30)
    buttons["back"] = back_button
    button_texts["back"] = back_text
    
    # calculate layout for 2x2 grid
    total_width = SECTION_WIDTH * 2 + SECTION_SPACING_X
    total_height = SECTION_HEIGHT * 2 + SECTION_SPACING_Y
    start_x = (SCREEN_WIDTH - total_width) // 2
    start_y = 200
    
    # tube dimensions at 0.5 size
    tube_width_scaled = int(72 * 0.5)
    tube_spacing = 20
    
    # create sections (2x2 grid)
    section_keys = list(HEURISTICS_INFO.keys())
    for idx, section_key in enumerate(section_keys):
        row = idx // 2
        col = idx % 2
        
        x = start_x + col * (SECTION_WIDTH + SECTION_SPACING_X)
        y = start_y + row * (SECTION_HEIGHT + SECTION_SPACING_Y)
        
        # render section title
        section_title = section_title_font.render(section_key, True, CREAM)
        section_title_rect = section_title.get_rect(center=(x + SECTION_WIDTH // 2, y + 30))
        
        # render description text
        description = HEURISTICS_INFO[section_key]
        description_lines = description.split('\n')
        line_surfaces = [description_font.render(line, True, CREAM) for line in description_lines]
        
        # calculate description position (centered below title)
        total_desc_height = sum([line.get_height() for line in line_surfaces]) + (len(line_surfaces) - 1) * 10
        desc_start_y = y + 80
        
        # calculate max description width
        desc_width = max([line.get_width() for line in line_surfaces]) if line_surfaces else 0
        
        # calculate total width needed for tube + spacing + description
        total_content_width = tube_width_scaled + tube_spacing + desc_width
        
        # center the group horizontally
        center_x = x + SECTION_WIDTH // 2
        tube_x = int(center_x - total_content_width // 2)
        description_x = tube_x + tube_width_scaled + tube_spacing
        
        # get tube configuration for this section
        tube_colors = TUBE_CONFIGS[section_key]
        
        sections[section_key] = {
            "rect": pygame.Rect(x, y, SECTION_WIDTH, SECTION_HEIGHT),
            "title": section_title,
            "title_rect": section_title_rect,
            "description_lines": line_surfaces,
            "description_start_y": desc_start_y,
            "description_x": description_x,
            "tube_x": tube_x,
            "tube_y": desc_start_y,
            "tube_colors": tube_colors
        }
    
    return buttons, button_texts, sections, title, title_rect


def draw_heuristics_info_screen(screen, buttons, button_texts, sections, title, title_rect):
    screen.fill(PURPLE)
    
    # draw border
    pygame.draw.rect(screen, CREAM, screen.get_rect(), BORDER_WIDTH)
    
    # draw title
    screen.blit(title, title_rect)
    
    # draw back button
    back_button = buttons["back"]
    back_text = button_texts["back"]
    screen.blit(back_text, back_text.get_rect(center=back_button.center))
    
    # draw sections
    for section_key, section_data in sections.items():
        # draw section title
        screen.blit(section_data["title"], section_data["title_rect"])
        
        # draw tube (50% size)
        tube_x = section_data["tube_x"]
        tube_y = section_data["tube_y"]
        draw_tube_outline(screen, tube_x, tube_y, size=0.5)
        draw_tube_liquid(screen, tube_x, tube_y, section_data["tube_colors"], size=0.5)
        
        # draw description lines
        y_offset = section_data["description_start_y"]
        for line_surface in section_data["description_lines"]:
            line_rect = line_surface.get_rect(topleft=(section_data["description_x"], y_offset))
            screen.blit(line_surface, line_rect)
            y_offset += line_surface.get_height() + 10
    
    pygame.display.flip()


def handle_heuristics_info_input(event, buttons):
    result = handle_button_input(event, buttons)
    return result
