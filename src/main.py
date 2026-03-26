from pathlib import Path
import pygame
from game.levels import LevelParser
from game.state import Board, Tube
from game_state import GameState
from ui.level_selector import setup_levels_screen, draw_levels_screen, handle_levels_input
from ui.initial_screen import setup_initial_screen, draw_initial_screen, handle_initial_screen_input

'''
from src.game.levels import LevelParser
from src.game.state import Board, Tube
from src.game_state import GameState
from src.ui.level_selector import setup_levels_screen, draw_levels_screen, handle_levels_input
'''

# Initialize pygame
pygame.init()

# Parse the level file
_parser = LevelParser(Path(__file__).parent.parent / "data" / "levels.json")
GAME_LEVELS = _parser.parse()

SCREEN_SIZE = (1280, 832)
SCREEN_MID_X = 640

# returns a Board object (containing tubes)
def loadGame(level):
    tupData = GAME_LEVELS[level].start

    myTubes = []

    for t in tupData:
        myTubes.append(Tube(t))
    
    return Board(myTubes)

def main():    
    # init screen and clock
    screen = pygame.display.set_mode(SCREEN_SIZE)
    clock = pygame.time.Clock()
    
    # game state
    current_state = GameState.INITIAL_SCREEN
    level_num = None
    available_levels = list(GAME_LEVELS.values())
    play_mode = None  # "ai" or "human"
    
    # ui state for initial screen
    initial_subtitle = None
    initial_subtitle_rect = None
    initial_buttons = None
    initial_button_texts = None
    
    # ui state for level select screen
    level_buttons = None
    level_text = None
    level_title = None
    level_title_rect = None
    
    # setup initial screen
    initial_subtitle, initial_subtitle_rect, initial_buttons, initial_button_texts = setup_initial_screen()
    
    # setup level select screen (will be initialized when needed)
    level_buttons, level_text, level_title, level_title_rect = setup_levels_screen(available_levels)
    

    running = True
    while running:
        # Handle events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            # Handle initial screen
            elif current_state == GameState.INITIAL_SCREEN:
                result = handle_initial_screen_input(event, initial_buttons)
                if result == "ai" or result == "human":
                    play_mode = result
                    current_state = GameState.LEVEL_SELECT
                elif result == "close":
                    running = False
                elif result == "help":
                    pass  # show help dialog
            
            # Handle level selection
            elif current_state == GameState.LEVEL_SELECT:
                selected = handle_levels_input(event, level_buttons)
                if selected:
                    level_num = selected
                    current_state = GameState.PLAYING
        
        # Draw current state
        if current_state == GameState.INITIAL_SCREEN:
            draw_initial_screen(screen, initial_subtitle, initial_subtitle_rect, initial_buttons, initial_button_texts)
        
        elif current_state == GameState.LEVEL_SELECT:
            draw_levels_screen(screen, level_buttons, level_text, level_title, level_title_rect)
        
        elif current_state == GameState.PLAYING:
            # Load and display the game
            selected_level = available_levels[level_num - 1]
            selected_level_id = selected_level.id
            start_data = selected_level.start
            
            print(f"Selected level: {level_num}")
            print(f"Start: {start_data}")
            
            myGame = loadGame(selected_level_id)
            print(f"\nLoaded Level {level_num}")
            print("Water Sort:", myGame.gameState())
            print("Is solved?:", myGame.isSolved())
            
            running = False
        
        clock.tick(60)
    
    pygame.quit()


if __name__ == "__main__":
    main()
