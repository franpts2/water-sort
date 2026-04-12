import pygame
from game_state import GameState
from game_session import GameSession

from ui.level_selector import setup_levels_screen, draw_levels_screen
from ui.initial_screen import setup_initial_screen, draw_initial_screen
from ui.instructions import setup_instructions_screen, draw_instructions_screen
from ui.algos_overview import setup_algos_overview_screen, draw_algos_overview_screen
from ui.algorithm_selector import setup_algorithm_screen, draw_algorithm_screen
from ui.heuristic_selector import setup_heuristic_screen, draw_heuristic_screen
from ui.heuristics_info import setup_heuristics_info_screen, draw_heuristics_info_screen
from ui.playing_screen import setup_playing_screen, draw_playing_screen
from ui.level_completed import setup_level_completed_screen, draw_level_completed_screen
from ui.computing_screen import setup_computing_screen, draw_computing_screen


class ScreenManager:
    """Manages UI screen setup, state & rendering"""
    
    def __init__(self):
        self.screens = {}  # cache all screen data
    
    def setup_all_screens(self, available_levels) -> None:
        self.screens['initial'] = self._setup_initial()
        self.screens['instructions'] = self._setup_instructions()
        self.screens['algos_overview'] = self._setup_algos_overview()
        self.screens['algorithm'] = self._setup_algorithm()
        self.screens['heuristic'] = self._setup_heuristic()
        self.screens['heuristics_info'] = self._setup_heuristics_info()
        self.screens['computing'] = self._setup_computing()
        self.screens['level_completed'] = self._setup_level_completed()
        self.screens['levels'] = self._setup_levels(available_levels)
        self.screens['playing'] = {}  # playing screen is set per-level
    
    def _setup_initial(self):
        subtitle, subtitle_rect, buttons, button_texts, logo, logo_rect = setup_initial_screen()
        return {
            'subtitle': subtitle,
            'subtitle_rect': subtitle_rect,
            'buttons': buttons,
            'button_texts': button_texts,
            'logo': logo,
            'logo_rect': logo_rect,
        }
    
    def _setup_instructions(self):
        buttons, button_texts, text_sections = setup_instructions_screen()
        return {
            'buttons': buttons,
            'button_texts': button_texts,
            'text_sections': text_sections,
        }
    
    def _setup_algos_overview(self):
        buttons, button_texts, title, title_rect, extra_elements = setup_algos_overview_screen()
        return {
            'buttons': buttons,
            'button_texts': button_texts,
            'title': title,
            'title_rect': title_rect,
            'extra_elements': extra_elements,
        }
    
    def _setup_algorithm(self):
        buttons, button_text, title, title_rect = setup_algorithm_screen()
        return {
            'buttons': buttons,
            'button_texts': button_text,
            'title': title,
            'title_rect': title_rect,
        }
    
    def _setup_heuristic(self):
        buttons, button_text, formula_texts, title, title_rect = setup_heuristic_screen()
        return {
            'buttons': buttons,
            'button_texts': button_text,
            'formula_texts': formula_texts,
            'title': title,
            'title_rect': title_rect,
        }
    
    def _setup_heuristics_info(self):
        buttons, button_texts, sections, title, title_rect = setup_heuristics_info_screen()
        return {
            'buttons': buttons,
            'button_texts': button_texts,
            'sections': sections,
            'title': title,
            'title_rect': title_rect,
        }
    
    def _setup_computing(self):
        buttons, button_texts = setup_computing_screen()
        return {
            'buttons': buttons,
            'button_texts': button_texts,
        }
    
    def _setup_level_completed(self):
        title, title_rect, buttons, button_texts, stats = setup_level_completed_screen()
        return {
            'title': title,
            'title_rect': title_rect,
            'buttons': buttons,
            'button_texts': button_texts,
            'stats': stats,
        }
    
    def _setup_levels(self, available_levels):
        buttons, text, title, title_rect = setup_levels_screen(available_levels)
        return {
            'buttons': buttons,
            'text': text,
            'title': title,
            'title_rect': title_rect,
        }
    
    def setup_playing_screen_for_level(self, level_num: int, play_mode: str) -> None:
        title, title_rect, buttons, button_texts = setup_playing_screen(level_num, play_mode)
        self.screens['playing'] = {
            'title': title,
            'title_rect': title_rect,
            'buttons': buttons,
            'button_texts': button_texts,
        }
    
    def update_level_completed_screen(self, show_next: bool, score: int, moves: int,
                                      elapsed_ms: int, level_num: int) -> None:
        title, title_rect, buttons, button_texts, stats = setup_level_completed_screen(
            show_next=show_next,
            score=score,
            moves=moves,
            elapsed_ms=elapsed_ms,
            level_num=level_num,
        )
        self.screens['level_completed'] = {
            'title': title,
            'title_rect': title_rect,
            'buttons': buttons,
            'button_texts': button_texts,
            'stats': stats,
        }
    
    def render(self, screen: pygame.Surface, session: GameSession, 
              computing_elapsed_ms: int = 0) -> None:
        """Render the current screen based on game state"""
        if session.current_state == GameState.INITIAL_SCREEN:
            self._render_initial(screen)
        elif session.current_state == GameState.INSTRUCTIONS:
            self._render_instructions(screen)
        elif session.current_state == GameState.ALGOS_OVERVIEW:
            self._render_algos_overview(screen)
        elif session.current_state == GameState.LEVEL_SELECT:
            self._render_levels(screen)
        elif session.current_state == GameState.ALGORITHM_SELECT:
            self._render_algorithm(screen)
        elif session.current_state == GameState.HEURISTIC_SELECT:
            self._render_heuristic(screen)
        elif session.current_state == GameState.HEURISTICS_INFO:
            self._render_heuristics_info(screen)
        elif session.current_state == GameState.COMPUTING:
            self._render_computing(screen, computing_elapsed_ms)
        elif session.current_state == GameState.PLAYING:
            self._render_playing(screen, session)
        elif session.current_state == GameState.LEVEL_COMPLETED:
            self._render_level_completed(screen)
    
    def _render_initial(self, screen):
        data = self.screens['initial']
        draw_initial_screen(screen, data['subtitle'], data['subtitle_rect'],
                          data['buttons'], data['button_texts'], 
                          data['logo'], data['logo_rect'])
    
    def _render_instructions(self, screen):
        data = self.screens['instructions']
        draw_instructions_screen(screen, data['buttons'], data['button_texts'],
                               data['text_sections'])
    
    def _render_algos_overview(self, screen):
        data = self.screens['algos_overview']
        draw_algos_overview_screen(screen, data['buttons'], data['button_texts'],
                                 data['title'], data['title_rect'],
                                 data['extra_elements'])
    
    def _render_levels(self, screen):
        data = self.screens['levels']
        draw_levels_screen(screen, data['buttons'], data['text'],
                         data['title'], data['title_rect'])
    
    def _render_algorithm(self, screen):
        data = self.screens['algorithm']
        draw_algorithm_screen(screen, data['buttons'], data['button_texts'],
                            data['title'], data['title_rect'])
    
    def _render_heuristic(self, screen):
        data = self.screens['heuristic']
        draw_heuristic_screen(screen, data['buttons'], data['button_texts'],
                            data['formula_texts'], data['title'],
                            data['title_rect'])
    
    def _render_heuristics_info(self, screen):
        data = self.screens['heuristics_info']
        draw_heuristics_info_screen(screen, data['buttons'],
                                  data['button_texts'], data['sections'],
                                  data['title'], data['title_rect'])
    
    def _render_computing(self, screen, elapsed_ms):
        data = self.screens['computing']
        draw_computing_screen(screen, data['buttons'], data['button_texts'],
                            elapsed_ms, None)
    
    def _render_playing(self, screen, session: GameSession):
        data = self.screens['playing']
        draw_playing_screen(screen, session.board, data['title'],
                          data['title_rect'], data['buttons'],
                          data['button_texts'], session.selected_tube_idx)
    
    def _render_level_completed(self, screen):
        data = self.screens['level_completed']
        draw_level_completed_screen(screen, data['title'],
                                  data['title_rect'], data['buttons'],
                                  data['button_texts'], data['stats'])
