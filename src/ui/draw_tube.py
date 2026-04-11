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
def draw_tube_outline(screen, x, y):
	left_x = x + TUBE_WALL // 2
	right_x = x + TUBE_WIDTH - (TUBE_WALL // 2)
	top_y = y + TUBE_WALL // 2

	radius = (TUBE_WIDTH - TUBE_WALL) / 2.0
	cx = x + TUBE_WIDTH / 2.0
	cy = y + TUBE_HEIGHT - (TUBE_WALL / 2.0) - radius

	pygame.draw.line(screen, GLASS, (left_x, top_y), (left_x, int(cy)), TUBE_WALL)
	pygame.draw.line(screen, GLASS, (right_x, top_y), (right_x, int(cy)), TUBE_WALL)
	pygame.draw.line(screen, GLASS, (left_x, top_y), (right_x, top_y), TUBE_WALL)

	points = []
	segments = 70
	for i in range(segments + 1):
		theta = math.pi * i / segments
		px = cx + radius * math.cos(theta)
		py = cy + radius * math.sin(theta)
		points.append((int(px), int(py)))
	pygame.draw.lines(screen, GLASS, False, points, TUBE_WALL)

# draws liquid layers for one tube (applies interior mask so liquid is clipped to tube's shape)
def draw_tube_liquid(screen, x, y, tube_content):
	liquid_surface = pygame.Surface((TUBE_WIDTH, TUBE_HEIGHT), pygame.SRCALPHA)
	mask = _tube_interior_mask()

	inner_top = TUBE_WALL + LIQUID_HEADSPACE
	inner_bottom = TUBE_HEIGHT - TUBE_WALL
	slot_height = (inner_bottom - inner_top) / 4.0

	# Tube content is stored bottom->top in the game model.
	for idx, color_id in enumerate(tube_content):
		color = LIQUID_COLORS.get(color_id, CREAM)
		y_top = inner_bottom - ((idx + 1) * slot_height)
		pygame.draw.rect(
			liquid_surface,
			color,
			(TUBE_WALL, int(y_top), TUBE_WIDTH - (2 * TUBE_WALL), int(math.ceil(slot_height) + 1)),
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
