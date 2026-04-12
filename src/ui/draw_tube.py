import math
import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from ui.colors import CREAM, GLASS, LIQUID_COLORS

# Tube geometry
TUBE_WIDTH = 72
TUBE_HEIGHT = 286
TUBE_WALL = 5
LIQUID_HEADSPACE = 50

# Board layout
BOARD_TOP = 340
H_SPACING = 28
V_SPACING = 56
MAX_COLS = 6
SELECT_LIFT = 26

# figuratively draws tube mask as rectangle + circle shape
def _tube_interior_mask():
	mask = pygame.Surface((TUBE_WIDTH, TUBE_HEIGHT), pygame.SRCALPHA)

	inner_left = TUBE_WALL
	inner_top = TUBE_WALL
	inner_width = TUBE_WIDTH - (2 * TUBE_WALL)
	inner_radius = inner_width // 2

	cx = TUBE_WIDTH // 2
	cy = TUBE_HEIGHT - TUBE_WALL - inner_radius

	rect_height = cy - inner_top
	pygame.draw.rect(mask, (255, 255, 255, 255), (inner_left, inner_top, inner_width, rect_height))
	pygame.draw.circle(mask, (255, 255, 255, 255), (cx, cy), inner_radius)

	return mask


# draws outline of tube
def draw_tube_outline(screen, x, y, size=1.0):
	tube_width = TUBE_WIDTH * size
	tube_height = TUBE_HEIGHT * size
	tube_wall = max(1, int(TUBE_WALL * size))
	
	left_x = x + tube_wall // 2
	right_x = x + tube_width - (tube_wall // 2)
	top_y = y + tube_wall // 2

	radius = (tube_width - tube_wall) / 2.0
	cx = x + tube_width / 2.0
	cy = y + tube_height - (tube_wall / 2.0) - radius

	pygame.draw.line(screen, GLASS, (left_x, top_y), (left_x, int(cy)), tube_wall)
	pygame.draw.line(screen, GLASS, (right_x, top_y), (right_x, int(cy)), tube_wall)
	pygame.draw.line(screen, GLASS, (left_x, top_y), (right_x, top_y), tube_wall)

	points = []
	segments = 70
	for i in range(segments + 1):
		theta = math.pi * i / segments
		px = cx + radius * math.cos(theta)
		py = cy + radius * math.sin(theta)
		points.append((int(px), int(py)))
	pygame.draw.lines(screen, GLASS, False, points, tube_wall)

# draws liquid layers for one tube (applies interior mask so liquid is clipped to tube's shape)
def draw_tube_liquid(screen, x, y, tube_content, size=1.0):
	tube_width = TUBE_WIDTH * size
	tube_height = TUBE_HEIGHT * size
	tube_wall = max(1, int(TUBE_WALL * size))
	liquid_headspace = LIQUID_HEADSPACE * size
	
	liquid_surface = pygame.Surface((int(tube_width), int(tube_height)), pygame.SRCALPHA)
	
	# Create scaled mask
	mask = pygame.Surface((int(tube_width), int(tube_height)), pygame.SRCALPHA)
	inner_left = tube_wall
	inner_top = tube_wall
	inner_width = tube_width - (2 * tube_wall)
	inner_radius = inner_width // 2

	cx = tube_width / 2.0
	cy = tube_height - tube_wall - inner_radius

	rect_height = cy - inner_top
	pygame.draw.rect(mask, (255, 255, 255, 255), (inner_left, inner_top, inner_width, rect_height))
	pygame.draw.circle(mask, (255, 255, 255, 255), (int(cx), int(cy)), int(inner_radius))

	inner_top_liq = tube_wall + liquid_headspace
	inner_bottom = tube_height - tube_wall
	slot_height = (inner_bottom - inner_top_liq) / 4.0

	# Tube content is stored bottom->top in the game model.
	for idx, color_id in enumerate(tube_content):
		color = LIQUID_COLORS.get(color_id, CREAM)
		y_top = inner_bottom - ((idx + 1) * slot_height)
		pygame.draw.rect(
			liquid_surface,
			color,
			(tube_wall, int(y_top), tube_width - (2 * tube_wall), int(math.ceil(slot_height) + 1)),
		)

	liquid_surface.blit(mask, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
	screen.blit(liquid_surface, (x, y))

#
def compute_tube_positions(num_tubes):
	if num_tubes <= 0:
		return []

	cols = min(MAX_COLS, max(1, num_tubes))

	board_width = (cols * TUBE_WIDTH) + ((cols - 1) * H_SPACING)
	start_x = (SCREEN_WIDTH - board_width) // 2

	positions = []
	for idx in range(num_tubes):
		row = idx // cols
		col = idx % cols
		x = start_x + col * (TUBE_WIDTH + H_SPACING)
		y = BOARD_TOP + row * (TUBE_HEIGHT + V_SPACING)

		# If a row would go off-screen, compress vertical spacing.
		if y + TUBE_HEIGHT > SCREEN_HEIGHT - 20 and row > 0:
			y = BOARD_TOP + row * (TUBE_HEIGHT + 20)

		positions.append((x, y))
	return positions


def get_tube_rects(num_tubes, selected_tube_idx=None):
	positions = compute_tube_positions(num_tubes)
	rects = []
	for idx, (x, y) in enumerate(positions):
		if idx == selected_tube_idx:
			y -= SELECT_LIFT
		rects.append(pygame.Rect(x, y, TUBE_WIDTH, TUBE_HEIGHT))
	return rects


def get_clicked_tube_index(mouse_pos, num_tubes, selected_tube_idx=None):
	for idx, rect in enumerate(get_tube_rects(num_tubes, selected_tube_idx)):
		if rect.collidepoint(mouse_pos):
			return idx
	return None
