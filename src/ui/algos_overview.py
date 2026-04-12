import pygame
from .colors import PURPLE, CREAM
from .screens_utils import create_back_button, draw_ui_screen
from constants import FONT_PATH, SCREEN_WIDTH, SCREEN_MID_X, MENU_TITLE_Y

ALGO_INFO = {
    "DFS": "Explores deeply, guarantees\nsolution but may be slow",
    "BFS": "Explores level by level,\nguarantees shortest path\nbut memory intensive",
    "ITERATIVE DEEPENING": "Memory efficient, explores\ngradually by increasing\ndepth",
    "GREEDY": "Fastest, uses only heuristic\n(may fail)",
    "A*": "Uses heuristic to find\noptimal path efficiently",
    "WEIGHTED A*": "Faster than A*, may find\nsuboptimal solutions",
    "IDA*": "Combines iterative\ndeepening with A* heuristic,\nmemory efficient with\nheuristic guidance",
    "SMA*": "Memory-bounded version of\nA*, adapts to available\nmemory",
    "UNIFORM COST SEARCH": "Guarantees optimal path by\nexploring lowest-cost nodes\nfirst"
}

def _render_multiline_text(font, text, color):
    lines = text.split('\n')
    rendered_lines = [font.render(line, True, color) for line in lines]
    
    max_width = max(line.get_width() for line in rendered_lines)
    total_height = sum(line.get_height() for line in rendered_lines)
    
    surface = pygame.Surface((max_width, total_height), pygame.SRCALPHA)
    
    y_offset = 0
    for line in rendered_lines:
        x_pos = (max_width - line.get_width()) // 2
        surface.blit(line, (x_pos, y_offset))
        y_offset += line.get_height()
        
    return surface

def setup_algos_overview_screen():
    pygame.display.set_caption("Algorithms Overview")

    title_font = pygame.font.Font(FONT_PATH, 56)
    algo_title_font = pygame.font.Font(FONT_PATH, 36)
    algo_desc_font = pygame.font.Font(FONT_PATH, 28)

    title = title_font.render("ALGORITHMS OVERVIEW", True, CREAM)
    title_rect = title.get_rect(center=(SCREEN_MID_X, 80))

    back_button, back_text = create_back_button(spacing_from_left=30)
    
    buttons = {"back": back_button}
    button_texts = {"back": back_text}

    extra_elements = []
    
    num_cols = 3
    col_width = 320 
    grid_width = num_cols * col_width
    start_x_grid = (SCREEN_WIDTH - grid_width) // 2
    
    start_y = 160
    y_spacing = 220
    
    algo_keys = list(ALGO_INFO.keys())
    
    for i in range(3): # rows
        for j in range(3): # cols
            idx = i * 3 + j
            if idx >= len(algo_keys):
                break
            
            key = algo_keys[idx]
            
            col_center_x = start_x_grid + (j * col_width) + (col_width // 2)

            # Title
            title_surf = algo_title_font.render(key, True, CREAM)
            title_pos_y = start_y + i * y_spacing
            title_rect_elem = title_surf.get_rect(center=(col_center_x, title_pos_y))
            extra_elements.append((title_surf, title_rect_elem))
            
            # Description
            desc_surf = _render_multiline_text(algo_desc_font, ALGO_INFO[key], CREAM)
            desc_y = title_rect_elem.bottom + 30  # 30 pixels of space
            desc_rect = desc_surf.get_rect(midtop=(col_center_x, desc_y))
            extra_elements.append((desc_surf, desc_rect))

    return buttons, button_texts, title, title_rect, extra_elements

def draw_algos_overview_screen(screen, buttons, button_texts, title, title_rect, extra_elements):
    draw_ui_screen(screen, title, title_rect, buttons, button_texts, extra_elements, border_radius=lambda k: 20)

def handle_algos_overview_input(event, buttons):
    if event.type == pygame.MOUSEBUTTONDOWN:
        if buttons["back"].collidepoint(event.pos):
            return "back"
    return None
