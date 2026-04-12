from pathlib import Path
from time import perf_counter
import pygame

from game.levels import LevelParser
from game.state import Board, Tube
from game.moves import pour
from game_state import GameState
from game.hints import apply_hint

from constants import SCREEN_SIZE

from ui.level_selector import setup_levels_screen, draw_levels_screen, handle_levels_input
from ui.initial_screen import setup_initial_screen, draw_initial_screen, handle_initial_screen_input
from ui.instructions import setup_instructions_screen, draw_instructions_screen, handle_instructions_input
from ui.algorithm_selector import setup_algorithm_screen, draw_algorithm_screen, handle_algorithm_input
from ui.heuristic_selector import setup_heuristic_screen, draw_heuristic_screen, handle_heuristic_input
from ui.heuristics_info import setup_heuristics_info_screen, draw_heuristics_info_screen, handle_heuristics_info_input
from ui.playing_screen import setup_playing_screen, draw_playing_screen, handle_playing_input
from ui.draw_tube import get_clicked_tube_index
from ai.dfs import dfs_solve
from ai.a_star import a_star_solve
from ai.weighted_a_star import weighted_a_star_solve
from ai.greedy import greedy_solve
from ai.ida_star import ida_star_solve
from ai.iterative_deepening import iddfs_solve
from ai.sma_star import sma_star_solve
from ai.heuristics import calc_heuristic_simple, calc_heuristic_advanced
from ai.solution_writer import SolutionWriter

# Initialize pygame
pygame.init()

_parser = LevelParser(Path(__file__).parent.parent / "data" / "levels.json")
GAME_LEVELS = _parser.parse()
METRICS_FILE = Path(__file__).parent.parent / "data" / "algorithm_metrics.txt"
solution_writer = SolutionWriter(METRICS_FILE)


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
    algorithm = None  # Selected algorithm
    heuristic = None  # Selected heuristic ("SIMPLE" or "ADVANCED")
    heuristic_function = None  # The actual heuristic function to use
    solution_writer = SolutionWriter(METRICS_FILE)


    board = None
    solution = None
    move_index = 0
    
    # ui states
    initial_subtitle = None
    initial_subtitle_rect = None
    initial_buttons = None
    initial_button_texts = None
    initial_logo = None
    initial_logo_rect = None
    
    instructions_buttons = None
    instructions_button_texts = None
    instructions_text_sections = None
    instructions_previous_state = None
    
    algorithm_buttons = None
    algorithm_button_text = None
    algorithm_title = None
    algorithm_title_rect = None
    
    heuristic_buttons = None
    heuristic_button_text = None
    heuristic_formula_texts = None
    heuristic_title = None
    heuristic_title_rect = None
    
    heuristics_info_buttons = None
    heuristics_info_button_texts = None
    heuristics_info_sections = None
    heuristics_info_title = None
    heuristics_info_title_rect = None
    heuristics_info_previous_state = None

    play_title = None
    play_title_rect = None
    play_buttons = None
    play_button_texts = None
    selected_tube_idx = None
    last_ai_move_time = 0
    ai_move_delay_ms = 350
    
    level_buttons = None
    level_text = None
    level_title = None
    level_title_rect = None
    
    # setup screens
    initial_subtitle, initial_subtitle_rect, initial_buttons, initial_button_texts, initial_logo, initial_logo_rect = setup_initial_screen()
    instructions_buttons, instructions_button_texts, instructions_text_sections = setup_instructions_screen()
    algorithm_buttons, algorithm_button_text, algorithm_title, algorithm_title_rect = setup_algorithm_screen()
    heuristic_buttons, heuristic_button_text, heuristic_formula_texts, heuristic_title, heuristic_title_rect = setup_heuristic_screen()
    heuristics_info_buttons, heuristics_info_button_texts, heuristics_info_sections, heuristics_info_title, heuristics_info_title_rect = setup_heuristics_info_screen()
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
                    instructions_previous_state = GameState.INITIAL_SCREEN
                    current_state = GameState.INSTRUCTIONS
            
            # Handle level selection
            elif current_state == GameState.LEVEL_SELECT:
                selected = handle_levels_input(event, level_buttons)
                if selected == "back":
                    current_state = GameState.INITIAL_SCREEN
                elif selected:
                    level_num = selected
                    if play_mode == "ai":
                        current_state = GameState.ALGORITHM_SELECT
                    else:
                        print(f"Mode: {play_mode}, Level: {level_num}")
                        board = None
                        solution = None
                        move_index = 0
                        play_title = None
                        selected_tube_idx = None
                        current_state = GameState.PLAYING
            
            # Handle algorithm selection
            elif current_state == GameState.ALGORITHM_SELECT:
                selected_algo = handle_algorithm_input(event, algorithm_buttons)
                if selected_algo == "back":
                    current_state = GameState.LEVEL_SELECT
                elif selected_algo:
                    algorithm = selected_algo
                    # Check if algorithm requires a heuristic
                    if algorithm in ("GREEDY", "A*", "WEIGHTED A*", "IDA*", "SMA*"):
                        current_state = GameState.HEURISTIC_SELECT
                    else:
                        print(f"Mode: {play_mode}, Algorithm: {algorithm}, Level: {level_num}")
                        board = None
                        solution = None
                        move_index = 0
                        play_title = None
                        selected_tube_idx = None
                        current_state = GameState.PLAYING
            
            # Handle heuristic selection
            elif current_state == GameState.HEURISTIC_SELECT:
                selected_heuristic = handle_heuristic_input(event, heuristic_buttons)
                if selected_heuristic == "back":
                    current_state = GameState.ALGORITHM_SELECT
                elif selected_heuristic == "help":
                    heuristics_info_previous_state = GameState.HEURISTIC_SELECT
                    current_state = GameState.HEURISTICS_INFO
                elif selected_heuristic:
                    heuristic = selected_heuristic
                    if heuristic == "SIMPLE":
                        heuristic_function = calc_heuristic_simple
                    elif heuristic == "ADVANCED":
                        heuristic_function = calc_heuristic_advanced
                    print(f"Mode: {play_mode}, Algorithm: {algorithm}, Heuristic: {heuristic}, Level: {level_num}")
                    board = None
                    solution = None
                    move_index = 0
                    play_title = None
                    selected_tube_idx = None
                    current_state = GameState.PLAYING
            
            # Handle heuristics info screen
            elif current_state == GameState.HEURISTICS_INFO:
                result = handle_heuristics_info_input(event, heuristics_info_buttons)
                if result == "back":
                    current_state = heuristics_info_previous_state
            
            # Handle instructions screen
            elif current_state == GameState.INSTRUCTIONS:
                result = handle_instructions_input(event, instructions_buttons)
                if result == "back":
                    current_state = instructions_previous_state

            elif current_state == GameState.PLAYING:
                result = handle_playing_input(event, play_buttons) if play_buttons else None
                if result == "back":
                    board = None
                    solution = None
                    move_index = 0
                    play_title = None
                    selected_tube_idx = None
                    current_state = GameState.LEVEL_SELECT
                elif result == "hint":
                    if apply_hint(board):
                        selected_tube_idx = None
                        if board.isSolved():
                            print("Puzzle solved!")
                elif play_mode == "human" and board is not None and event.type == pygame.MOUSEBUTTONDOWN:
                    clicked_tube_idx = get_clicked_tube_index(event.pos, len(board.tubes), selected_tube_idx)

                    if clicked_tube_idx is None:
                        selected_tube_idx = None
                    elif selected_tube_idx is None:
                        if board.tubes[clicked_tube_idx].content:
                            selected_tube_idx = clicked_tube_idx
                    elif clicked_tube_idx == selected_tube_idx:
                        selected_tube_idx = None
                    else:
                        moved = pour(board.tubes[selected_tube_idx], board.tubes[clicked_tube_idx])
                        if moved:
                            if board.isSolved():
                                print("Puzzle solved!")
                            selected_tube_idx = None
        
        # Draw current state
        if current_state == GameState.INITIAL_SCREEN:
            draw_initial_screen(screen, initial_subtitle, initial_subtitle_rect, initial_buttons, initial_button_texts, initial_logo, initial_logo_rect)
        
        elif current_state == GameState.INSTRUCTIONS:
            draw_instructions_screen(screen, instructions_buttons, instructions_button_texts, instructions_text_sections)
        
        elif current_state == GameState.LEVEL_SELECT:
            draw_levels_screen(screen, level_buttons, level_text, level_title, level_title_rect)
        
        elif current_state == GameState.ALGORITHM_SELECT:
            draw_algorithm_screen(screen, algorithm_buttons, algorithm_button_text, algorithm_title, algorithm_title_rect)
        
        elif current_state == GameState.HEURISTIC_SELECT:
            draw_heuristic_screen(screen, heuristic_buttons, heuristic_button_text, heuristic_formula_texts, heuristic_title, heuristic_title_rect)
        
        elif current_state == GameState.HEURISTICS_INFO:
            draw_heuristics_info_screen(screen, heuristics_info_buttons, heuristics_info_button_texts, heuristics_info_sections, heuristics_info_title, heuristics_info_title_rect)
        
        elif current_state == GameState.PLAYING:
            # Load and display the game
            if board is None:
                board = loadGame(level_num)
                selected_tube_idx = None
                play_title, play_title_rect, play_buttons, play_button_texts = setup_playing_screen(level_num, play_mode)
                last_ai_move_time = pygame.time.get_ticks()
                
                if play_mode == "ai":
                    solve_start = perf_counter()


                    if algorithm == "DFS":
                        print(f"Solving level {level_num} with DFS...")
                        solution = dfs_solve(board)
                    elif algorithm == "A*":
                        print(f"Solving level {level_num} with A* (Heuristic: {heuristic})...")
                        solution = a_star_solve(board, heuristic_function)
                    elif algorithm == "WEIGHTED A*":
                        print(f"Solving level {level_num} with Weighted A* (Heuristic: {heuristic})...")
                        solution = weighted_a_star_solve(board, heuristic_function)
                    elif algorithm == "GREEDY":
                        print(f"Solving level {level_num} with Greedy (Heuristic: {heuristic})...")
                        solution = greedy_solve(board, heuristic_function)
                    elif algorithm == "ITERATIVE\nDEEPENING":
                        print(f"Solving level {level_num} with Iterative Deepening...")
                        solution = iddfs_solve(board)
                    elif algorithm == "IDA*":
                        print(f"Solving level {level_num} with IDA* (Heuristic: {heuristic})...")
                        solution = ida_star_solve(board, heuristic_function)
                    elif algorithm == "SMA*":
                        print(f"Solving level {level_num} with SMA* (Heuristic: {heuristic})...")
                        solution = sma_star_solve(board, heuristic_function)
                    else:
                        print(f"Algorithm {algorithm} not implemented yet")
                        solution = None
                    
                    elapsed_seconds = perf_counter() - solve_start

                    solution_writer.write_run(
                        algorithm=algorithm,
                        level=level_num,
                        heuristic=heuristic,
                        path=solution,
                        elapsed_seconds=elapsed_seconds,
                        extra_metrics={
                            "Initial tube count": str(len(board.tubes)),
                        },
                    )
                    print(f"Run metrics saved to: {METRICS_FILE}")

                    if solution is not None:
                        print(f"Solution found in {len(solution)} moves and {elapsed_seconds:.6f} seconds!")
                        for idx, (source, dest) in enumerate(solution, 1):
                            print(f"  Move {idx}: Tube {source} -> Tube {dest}")
                    else:
                        print("No solution found!")
            
            # execute AI solution if available
            if play_mode == "ai" and solution and move_index < len(solution):
                now = pygame.time.get_ticks()
                if now - last_ai_move_time >= ai_move_delay_ms:
                    source_idx, dest_idx = solution[move_index]
                    pour(board.tubes[source_idx], board.tubes[dest_idx])
                    move_index += 1
                    last_ai_move_time = now
                    
                    if board.isSolved():
                        print("Puzzle solved!")

            draw_playing_screen(screen, board, play_title, play_title_rect, play_buttons, play_button_texts, selected_tube_idx)
        
        clock.tick(60)
    
    pygame.quit()


if __name__ == "__main__":
    main()
