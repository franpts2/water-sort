import pygame

from constants import FONT_PATH, SCREEN_WIDTH, SCREEN_MID_X, SCREEN_MID_Y, BORDER_WIDTH
from ui.colors import PURPLE, CREAM


TITLE_Y = SCREEN_MID_Y - 90
BUTTON_WIDTH = 300
BUTTON_HEIGHT = 84
BUTTON_SPACING = 40
BUTTON_Y = SCREEN_MID_Y + 90
BUTTON_BORDER_RADIUS = 42


def setup_level_completed_screen(show_next=True):
	pygame.display.set_caption("Water Sort")

	title_font = pygame.font.Font(FONT_PATH, 72)
	button_font = pygame.font.Font(FONT_PATH, 46)

	title = title_font.render("LEVEL COMPLETED!", True, CREAM)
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

	return title, title_rect, buttons, button_texts


def draw_level_completed_screen(screen, title, title_rect, buttons, button_texts):
	screen.fill(PURPLE)
	pygame.draw.rect(screen, CREAM, screen.get_rect(), BORDER_WIDTH)
	screen.blit(title, title_rect)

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
