import pygame

from constants import FONT_PATH, SCREEN_WIDTH, SCREEN_MID_X, SCREEN_MID_Y, BORDER_WIDTH
from ui.colors import PURPLE, CREAM


TITLE_Y = SCREEN_MID_Y - 90
BUTTON_WIDTH = 260
BUTTON_HEIGHT = 72
BUTTON_SPACING = 32
BUTTON_Y = SCREEN_MID_Y + 200
BUTTON_BORDER_RADIUS = 36
SCORE_LABEL_Y = SCREEN_MID_Y + 2
SCORE_VALUE_Y = SCREEN_MID_Y + 62
DETAILS_Y = SCREEN_MID_Y + 122


def setup_level_completed_screen(show_next=True, score=None, moves=None, elapsed_ms=None, level_num=None):
	pygame.display.set_caption("Water Sort")

	title_font = pygame.font.Font(FONT_PATH, 72)
	button_font = pygame.font.Font(FONT_PATH, 38)
	score_label_font = pygame.font.Font(FONT_PATH, 24)
	score_font = pygame.font.Font(FONT_PATH, 120)
	score_suffix_font = pygame.font.Font(FONT_PATH, 34)
	stats_font = pygame.font.Font(FONT_PATH, 24)

	if level_num is not None:
		title_text = f"LEVEL {level_num} COMPLETED!"
	else:
		title_text = "LEVEL COMPLETED!"
	title = title_font.render(title_text, True, CREAM)
	title_rect = title.get_rect(center=(SCREEN_MID_X, TITLE_Y))

	if show_next:
		total_width = BUTTON_WIDTH * 2 + BUTTON_SPACING
		start_x = (SCREEN_WIDTH - total_width) // 2
		home_button = pygame.Rect(start_x, BUTTON_Y, BUTTON_WIDTH, BUTTON_HEIGHT)
		next_button = pygame.Rect(start_x + BUTTON_WIDTH + BUTTON_SPACING, BUTTON_Y, BUTTON_WIDTH, BUTTON_HEIGHT)
	else:
		home_button = pygame.Rect((SCREEN_WIDTH - BUTTON_WIDTH) // 2, BUTTON_Y, BUTTON_WIDTH, BUTTON_HEIGHT)

	home_text = button_font.render("BACK TO HOME", True, PURPLE)
	next_text = button_font.render("NEXT LEVEL", True, PURPLE)

	buttons = {
		"home": home_button,
	}

	button_texts = {
		"home": (home_text, home_text.get_rect(center=home_button.center)),
	}

	if show_next:
		buttons["next"] = next_button
		button_texts["next"] = (next_text, next_text.get_rect(center=next_button.center))

	stats_texts = []
	if score is not None:
		score_label_text = score_label_font.render("SCORE:", True, CREAM)
		stats_texts.append((score_label_text, score_label_text.get_rect(center=(SCREEN_MID_X, SCORE_LABEL_Y))))
		score_text = score_font.render(f"{score}", True, CREAM)
		score_rect = score_text.get_rect(center=(SCREEN_MID_X - 18, SCORE_VALUE_Y))
		stats_texts.append((score_text, score_rect))
		score_suffix_text = score_suffix_font.render("/1000", True, CREAM)
		score_suffix_rect = score_suffix_text.get_rect(midleft=(score_rect.right + 10, score_rect.centery + 10))
		stats_texts.append((score_suffix_text, score_suffix_rect))

	if moves is not None or elapsed_ms is not None:
		elapsed_seconds = (elapsed_ms / 1000) if elapsed_ms is not None else 0
		moves_value = moves if moves is not None else "-"
		details_text = stats_font.render(f"MOVES: {moves_value}   TIME: {elapsed_seconds:.1f}s", True, CREAM)
		stats_texts.append((details_text, details_text.get_rect(center=(SCREEN_MID_X, DETAILS_Y))))

	return title, title_rect, buttons, button_texts, stats_texts


def draw_level_completed_screen(screen, title, title_rect, buttons, button_texts, stats_texts=None):
	screen.fill(PURPLE)
	pygame.draw.rect(screen, CREAM, screen.get_rect(), BORDER_WIDTH)
	screen.blit(title, title_rect)

	if stats_texts:
		for text, text_rect in stats_texts:
			screen.blit(text, text_rect)

	for key, rect in buttons.items():
		pygame.draw.rect(screen, CREAM, rect, border_radius=BUTTON_BORDER_RADIUS)
		text, text_rect = button_texts[key]
		screen.blit(text, text_rect)

	pygame.display.flip()


def handle_level_completed_input(event, buttons):
	if event.type == pygame.MOUSEBUTTONDOWN:
		for key, rect in buttons.items():
			if rect.collidepoint(event.pos):
				return key

	if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
		return "home"

	return None
