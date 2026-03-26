from pathlib import Path
import pygame
from game.levels import LevelParser
from game.state import Board, Tube
from game_state import GameState
from ui.difficulty_selector import setup_difficulty_screen, draw_difficulty_screen, handle_difficulty_input
from ui.level_selector import setup_levels_screen, draw_levels_screen, handle_levels_input

'''
from src.game.levels import LevelParser
from src.game.state import Board, Tube
from src.game_state import GameState
from src.ui.difficulty_selector import setup_difficulty_screen, draw_difficulty_screen, handle_difficulty_input
from src.ui.level_selector import setup_levels_screen, draw_levels_screen, handle_levels_input
'''

pygame.init()


# returns a Board object (containing tubes)
def loadGame(level):
    tupData = GAME_LEVELS[level].start

    myTubes = []

    for t in tupData:
        myTubes.append(Tube(t))
    
    return Board(myTubes)


# Parse the level file
_parser = LevelParser(Path(__file__).parent.parent / "data" / "levels.json")
GAME_LEVELS = _parser.parse()

# Initialize pygame
pygame.init()


# returns a Board object (containing tubes)
def loadGame(level):
    tupData = GAME_LEVELS[level].start

    myTubes = []

    for t in tupData:
        myTubes.append(Tube(t))
    
    return Board(myTubes)


def main():
    # init screen and clock
    screen = pygame.display.set_mode((800, 600))
    clock = pygame.time.Clock()
    
    # game state
    current_state = GameState.DIFFICULTY_SELECT
    difficulty = None
    level_num = None
    available_levels = None
    
    # ui state for current page
    difficulty_buttons = None
    difficulty_text = None
    difficulty_title = None
    difficulty_title_rect = None
    
    level_buttons = None
    level_text = None
    level_title = None
    level_title_rect = None
    
    # setup initial state
    difficulty_buttons, difficulty_text, difficulty_title, difficulty_title_rect = setup_difficulty_screen()
    

    running = True
    while running:
        # Handle events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            # Handle difficulty selection
            elif current_state == GameState.DIFFICULTY_SELECT:
                selected = handle_difficulty_input(event, difficulty_buttons)
                if selected:
                    difficulty = selected
                    available_levels = [lvl for lvl in GAME_LEVELS.values() if lvl.difficulty == difficulty]
                    level_buttons, level_text, level_title, level_title_rect = setup_levels_screen(available_levels, difficulty)
                    current_state = GameState.LEVEL_SELECT
            
            # Handle level selection
            elif current_state == GameState.LEVEL_SELECT:
                selected = handle_levels_input(event, level_buttons)
                if selected:
                    level_num = selected
                    current_state = GameState.PLAYING
        
        # Draw current state
        if current_state == GameState.DIFFICULTY_SELECT:
            draw_difficulty_screen(screen, difficulty_buttons, difficulty_text, difficulty_title, difficulty_title_rect)
        
        elif current_state == GameState.LEVEL_SELECT:
            draw_levels_screen(screen, level_buttons, level_text, level_title, level_title_rect)
        
        elif current_state == GameState.PLAYING:
            # Load and display the game
            selected_level = available_levels[level_num - 1]
            selected_level_id = selected_level.id
            start_data = selected_level.start
            
            print(f"Selected difficulty: {difficulty}")
            print(f"Selected level: {level_num}")
            print(f"Start: {start_data}")
            
            myGame = loadGame(selected_level_id)
            print(f"\nLoaded Level {level_num} ({difficulty})")
            print("Water Sort:", myGame.gameState())
            print("Is solved?:", myGame.isSolved())
            
            running = False
        
        clock.tick(60)
    
    pygame.quit()


if __name__ == "__main__":
    main()