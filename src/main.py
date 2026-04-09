from pathlib import Path
import pygame
from game.levels import LevelParser
from game.state import Board, Tube
from game.moves import pour
from game_state import GameState
from constants import SCREEN_SIZE
from ui.level_selector import setup_levels_screen, draw_levels_screen, handle_levels_input
from ui.initial_screen import setup_initial_screen, draw_initial_screen, handle_initial_screen_input
from ai.dfs import dfs_solve

# Initialize pygame
pygame.init()

_parser = LevelParser(Path(__file__).parent.parent / "data" / "levels.json")
GAME_LEVELS = _parser.parse()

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
    initial_logo = None
    initial_logo_rect = None
    
    # ui state for level select screen
    level_buttons = None
    level_text = None
    level_title = None
    level_title_rect = None
    
    # game state for PLAYING
    board = None
    solution = None
    move_index = 0
    
    # setup initial screen
    initial_subtitle, initial_subtitle_rect, initial_buttons, initial_button_texts, initial_logo, initial_logo_rect = setup_initial_screen()
    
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
                    print(f"Mode: {play_mode}, Level: {level_num}")
                    current_state = GameState.PLAYING
        
        # Draw current state
        if current_state == GameState.INITIAL_SCREEN:
            draw_initial_screen(screen, initial_subtitle, initial_subtitle_rect, initial_buttons, initial_button_texts, initial_logo, initial_logo_rect)
        
        elif current_state == GameState.LEVEL_SELECT:
            draw_levels_screen(screen, level_buttons, level_text, level_title, level_title_rect)
        
        elif current_state == GameState.PLAYING:
            # Load and display the game
            if board is None:
                board = loadGame(level_num)
                
                if play_mode == "ai":
                    print(f"Solving level {level_num} with DFS...")
                    solution = dfs_solve(board)
                    
                    if solution:
                        print(f"Solution found in {len(solution)} moves!")
                        for idx, (source, dest) in enumerate(solution, 1):
                            print(f"  Move {idx}: Tube {source} → Tube {dest}")
                    else:
                        print("No solution found!")
            
            # execute AI solution if available
            if play_mode == "ai" and solution and move_index < len(solution):
                source_idx, dest_idx = solution[move_index]
                pour(board.tubes[source_idx], board.tubes[dest_idx])
                move_index += 1
                
                if board.isSolved():
                    print("Puzzle solved!")
                    running = False
            
            running = False
        
        clock.tick(60)
    
    pygame.quit()


if __name__ == "__main__":
    main()
