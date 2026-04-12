from pathlib import Path
from time import perf_counter
import pygame
import threading
import sys

from game.levels import LevelParser
from game.state import Board, Tube
from game.moves import pour
from game.scoring import calculate_win_score
from game_state import GameState
from game.hints import apply_hint

from constants import SCREEN_SIZE

from ui.level_selector import setup_levels_screen, draw_levels_screen, handle_levels_input
from ui.initial_screen import setup_initial_screen, draw_initial_screen, handle_initial_screen_input
from ui.instructions import setup_instructions_screen, draw_instructions_screen, handle_instructions_input
from ui.algos_overview import setup_algos_overview_screen, draw_algos_overview_screen, handle_algos_overview_input
from ui.algorithm_selector import setup_algorithm_screen, draw_algorithm_screen, handle_algorithm_input
from ui.heuristic_selector import setup_heuristic_screen, draw_heuristic_screen, handle_heuristic_input
from ui.heuristics_info import setup_heuristics_info_screen, draw_heuristics_info_screen, handle_heuristics_info_input
from ui.playing_screen import setup_playing_screen, draw_playing_screen, handle_playing_input
from ui.level_completed import setup_level_completed_screen, draw_level_completed_screen, handle_level_completed_input
from ui.computing_screen import setup_computing_screen, draw_computing_screen
from ui.screens_utils import handle_button_input
from ui.draw_tube import get_clicked_tube_index
from ai.dfs import dfs_solve
from ai.bfs import bfs_solve
from ai.ucs import ucs_solve
from ai.a_star import a_star_solve
from ai.weighted_a_star import weighted_a_star_solve
from ai.greedy import greedy_solve
from ai.ida_star import ida_star_solve
from ai.iterative_deepening import iddfs_solve
from ai.sma_star import sma_star_solve
from ai.heuristics import calc_heuristic_simple, calc_heuristic_advanced
from ai.heuristic_checks import count_trapped
from ai.solution_writer import SolutionWriter

# Initialize pygame
pygame.init()

# Increase recursion limit to handle deeper searches
sys.setrecursionlimit(10000)

# Timeout configuration (3 minutes)
TIMEOUT_SECONDS = 180

_parser = LevelParser(Path(__file__).parent.parent / "data" / "levels.json")
GAME_LEVELS = _parser.parse()
# METRICS_FILE = Path(__file__).parent.parent / "data" / "algorithm_metrics.txt"
METRICS_FILE = Path(__file__).parent.parent / "data" / "algorithm_metrics_v2.txt"

solution_writer = SolutionWriter(METRICS_FILE)


# returns a Board object (containing tubes)
def loadGame(level):
    tupData = GAME_LEVELS[level].start

    myTubes = []

    for t in tupData:
        myTubes.append(Tube(t))
    
    return Board(myTubes)


# Helper class to store computation result
class ComputationResult:
    def __init__(self):
        self.solution = None
        self.completed = False
        self.timed_out = False


def run_algorithm_thread(board, algorithm, heuristic_function, result_container):
    """Run the selected algorithm in a separate thread and store the result."""
    try:
        if algorithm == "DFS":
            result_container.solution = dfs_solve(board)
        elif algorithm == "BFS":
            result_container.solution = bfs_solve(board)
        elif algorithm == "UNIFORM COST\nSEARCH":
            result_container.solution = ucs_solve(board)
        elif algorithm == "ITERATIVE\nDEEPENING":
            result_container.solution = iddfs_solve(board)
        elif algorithm == "A*":
            result_container.solution = a_star_solve(board, heuristic_function)
        elif algorithm == "WEIGHTED A*":
            result_container.solution = weighted_a_star_solve(board, heuristic_function)
        elif algorithm == "GREEDY":
            result_container.solution = greedy_solve(board, heuristic_function)
        elif algorithm == "IDA*":
            result_container.solution = ida_star_solve(board, heuristic_function)
        elif algorithm == "SMA*":
            result_container.solution = sma_star_solve(board, heuristic_function)
    except Exception as e:
        print(f"Error during algorithm computation: {e}")
        result_container.solution = None
    finally:
        result_container.completed = True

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
    level_start_time_ms = None
    level_move_count = 0
    level_completed_score = None
    algorithm_computation_time_ms = 0
    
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
    
    algos_overview_buttons = None
    algos_overview_button_texts = None
    algos_overview_title = None
    algos_overview_title_rect = None
    algos_overview_extra_elements = None
    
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
    
    # Computing state variables
    computing_thread = None
    computation_result = None
    computing_start_time = None
    computing_start_perf = None
    computing_buttons = None
    computing_button_texts = None

    level_completed_title = None
    level_completed_title_rect = None
    level_completed_buttons = None
    level_completed_button_texts = None
    level_completed_stats = None
    
    level_buttons = None
    level_text = None
    level_title = None
    level_title_rect = None
    
    # setup screens
    initial_subtitle, initial_subtitle_rect, initial_buttons, initial_button_texts, initial_logo, initial_logo_rect = setup_initial_screen()
    instructions_buttons, instructions_button_texts, instructions_text_sections = setup_instructions_screen()
    algos_overview_buttons, algos_overview_button_texts, algos_overview_title, algos_overview_title_rect, algos_overview_extra_elements = setup_algos_overview_screen()
    algorithm_buttons, algorithm_button_text, algorithm_title, algorithm_title_rect = setup_algorithm_screen()
    heuristic_buttons, heuristic_button_text, heuristic_formula_texts, heuristic_title, heuristic_title_rect = setup_heuristic_screen()
    heuristics_info_buttons, heuristics_info_button_texts, heuristics_info_sections, heuristics_info_title, heuristics_info_title_rect = setup_heuristics_info_screen()
    computing_buttons, computing_button_texts = setup_computing_screen()
    level_completed_title, level_completed_title_rect, level_completed_buttons, level_completed_button_texts, level_completed_stats = setup_level_completed_screen()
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

            # Handle instructions screen
            elif current_state == GameState.INSTRUCTIONS:
                result = handle_instructions_input(event, instructions_buttons)
                if result == "back":
                    current_state = instructions_previous_state
            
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
                        board = loadGame(level_num)
                        solution = None
                        move_index = 0
                        level_move_count = 0
                        algorithm_computation_time_ms = 0
                        level_start_time_ms = pygame.time.get_ticks()
                        level_completed_score = None
                        play_title, play_title_rect, play_buttons, play_button_texts = setup_playing_screen(level_num, play_mode)
                        selected_tube_idx = None
                        last_ai_move_time = pygame.time.get_ticks()
                        current_state = GameState.PLAYING
            
            # Handle algorithm selection
            elif current_state == GameState.ALGORITHM_SELECT:
                result = handle_algorithm_input(event, algorithm_buttons)
                if result == "back":
                    current_state = GameState.LEVEL_SELECT
                elif result == "algos_overview":
                    current_state = GameState.ALGOS_OVERVIEW
                elif result:
                    algorithm = result
                    if algorithm in ["GREEDY", "A*", "WEIGHTED A*", "IDA*", "SMA*"]:
                        current_state = GameState.HEURISTIC_SELECT
                    else:
                        # No heuristic needed, start computing
                        board = loadGame(level_num)
                        computation_result = ComputationResult()
                        computing_thread = threading.Thread(
                            target=run_algorithm_thread,
                            args=(board, algorithm, None, computation_result),
                            daemon=True
                        )
                        computing_thread.start()
                        computing_start_time = pygame.time.get_ticks()
                        computing_start_perf = perf_counter()
                        current_state = GameState.COMPUTING
            
            elif current_state == GameState.ALGOS_OVERVIEW:
                result = handle_algos_overview_input(event, algos_overview_buttons)
                if result == "back":
                    current_state = GameState.ALGORITHM_SELECT

            # Handle heuristic selection
            elif current_state == GameState.HEURISTIC_SELECT:
                result = handle_heuristic_input(event, heuristic_buttons)
                if result == "back":
                    current_state = GameState.ALGORITHM_SELECT
                elif result == "info":
                    heuristics_info_previous_state = GameState.HEURISTIC_SELECT
                    current_state = GameState.HEURISTICS_INFO
                elif result:
                    heuristic = result
                    heuristic_function = calc_heuristic_simple if heuristic == "SIMPLE" else calc_heuristic_advanced
                    board = loadGame(level_num)
                    # Start computation in a separate thread
                    computation_result = ComputationResult()
                    computing_thread = threading.Thread(
                        target=run_algorithm_thread,
                        args=(board, algorithm, heuristic_function, computation_result),
                        daemon=True
                    )
                    computing_thread.start()
                    computing_start_time = pygame.time.get_ticks()
                    computing_start_perf = perf_counter()
                    current_state = GameState.COMPUTING
            
            # Handle heuristics info screen
            elif current_state == GameState.HEURISTICS_INFO:
                result = handle_heuristics_info_input(event, heuristics_info_buttons)
                if result == "back":
                    current_state = heuristics_info_previous_state

            # Handle computing screen
            elif current_state == GameState.COMPUTING:
                result = handle_button_input(event, computing_buttons)
                if result == "back":
                    current_state = GameState.ALGORITHM_SELECT
                    board = None
                    solution = None
                    move_index = 0
                    level_move_count = 0
                    level_start_time_ms = None
                    level_completed_score = None
                    algorithm_computation_time_ms = 0

            # Handle playing screen
            elif current_state == GameState.PLAYING:
                if play_mode == "human":
                    result = handle_playing_input(event, play_buttons)
                    if result == "back":
                        current_state = GameState.LEVEL_SELECT
                        board = None
                        selected_tube_idx = None
                        solution = None
                        move_index = 0
                        level_move_count = 0
                        level_start_time_ms = None
                        level_completed_score = None
                        algorithm_computation_time_ms = 0
                    elif result == "reset":
                        board = loadGame(level_num)
                        selected_tube_idx = None
                        solution = None
                        move_index = 0
                        level_move_count = 0
                        algorithm_computation_time_ms = 0
                        level_start_time_ms = pygame.time.get_ticks()
                        level_completed_score = None
                    elif result == "hint":
                        if apply_hint(board):
                            level_move_count += 1
                    elif board is not None and event.type == pygame.MOUSEBUTTONDOWN:
                        clicked_tube_idx = get_clicked_tube_index(event.pos, len(board.tubes), selected_tube_idx)
                        if clicked_tube_idx is None:
                            selected_tube_idx = None
                        elif selected_tube_idx is None:
                            if board.tubes[clicked_tube_idx].content and not board.tubes[clicked_tube_idx].isLocked:
                                selected_tube_idx = clicked_tube_idx
                        elif clicked_tube_idx == selected_tube_idx:
                            selected_tube_idx = None
                        else:
                            moved = pour(board.tubes[selected_tube_idx], board.tubes[clicked_tube_idx])
                            if moved:
                                level_move_count += 1
                                selected_tube_idx = None
                elif play_mode == "ai":
                    result = handle_playing_input(event, play_buttons)
                    if result == "back":
                        current_state = GameState.ALGORITHM_SELECT
                        board = None
                        solution = None
                        move_index = 0
                        level_move_count = 0
                        level_start_time_ms = None
                        level_completed_score = None

            elif current_state == GameState.LEVEL_COMPLETED:
                result = handle_level_completed_input(event, level_completed_buttons)
                if result == "home":
                    current_state = GameState.LEVEL_SELECT
                    board = None
                    solution = None
                    move_index = 0
                    selected_tube_idx = None
                    level_move_count = 0
                    level_start_time_ms = None
                    level_completed_score = None
                    algorithm_computation_time_ms = 0
                elif result == "next":
                    next_level = level_num + 1 if level_num is not None else None
                    if next_level is None or next_level > len(available_levels):
                        current_state = GameState.LEVEL_SELECT
                        board = None
                        solution = None
                        move_index = 0
                        selected_tube_idx = None
                        level_move_count = 0
                        level_start_time_ms = None
                        level_completed_score = None
                        algorithm_computation_time_ms = 0
                    else:
                        level_num = next_level
                        selected_tube_idx = None
                        move_index = 0
                        solution = None
                        level_move_count = 0
                        level_start_time_ms = None
                        level_completed_score = None
                        algorithm_computation_time_ms = 0

                        if play_mode == "ai":
                            board = loadGame(level_num)
                            computation_result = ComputationResult()
                            computing_thread = threading.Thread(
                                target=run_algorithm_thread,
                                args=(board, algorithm, heuristic_function, computation_result),
                                daemon=True
                            )
                            computing_thread.start()
                            computing_start_time = pygame.time.get_ticks()
                            computing_start_perf = perf_counter()
                            current_state = GameState.COMPUTING
                        else:
                            board = loadGame(level_num)
                            level_start_time_ms = pygame.time.get_ticks()
                            play_title, play_title_rect, play_buttons, play_button_texts = setup_playing_screen(level_num, play_mode)
                            last_ai_move_time = pygame.time.get_ticks()
                            current_state = GameState.PLAYING

        # Draw screen
        if current_state == GameState.INITIAL_SCREEN:
            draw_initial_screen(screen, initial_subtitle, initial_subtitle_rect, initial_buttons, initial_button_texts, initial_logo, initial_logo_rect)
        
        elif current_state == GameState.INSTRUCTIONS:
            draw_instructions_screen(screen, instructions_buttons, instructions_button_texts, instructions_text_sections)
        
        elif current_state == GameState.ALGOS_OVERVIEW:
            draw_algos_overview_screen(screen, algos_overview_buttons, algos_overview_button_texts, algos_overview_title, algos_overview_title_rect, algos_overview_extra_elements)
            
        elif current_state == GameState.LEVEL_SELECT:
            draw_levels_screen(screen, level_buttons, level_text, level_title, level_title_rect)
        
        elif current_state == GameState.ALGORITHM_SELECT:
            draw_algorithm_screen(screen, algorithm_buttons, algorithm_button_text, algorithm_title, algorithm_title_rect)
            
        elif current_state == GameState.HEURISTIC_SELECT:
            draw_heuristic_screen(screen, heuristic_buttons, heuristic_button_text, heuristic_formula_texts, heuristic_title, heuristic_title_rect)
            
        elif current_state == GameState.HEURISTICS_INFO:
            draw_heuristics_info_screen(screen, heuristics_info_buttons, heuristics_info_button_texts, heuristics_info_sections, heuristics_info_title, heuristics_info_title_rect)
        
        elif current_state == GameState.COMPUTING:
            draw_computing_screen(screen, computing_buttons, computing_button_texts, pygame.time.get_ticks() - computing_start_time, computing_start_time)
            
            # Check if computation has exceeded timeout
            elapsed_ms = pygame.time.get_ticks() - computing_start_time
            if elapsed_ms > TIMEOUT_SECONDS * 1000 and not computation_result.completed:
                # Force timeout
                computation_result.timed_out = True
                computation_result.completed = True
                computation_result.solution = None
            
            # Check if computation is complete
            if computation_result.completed:
                raw_result = computation_result.solution
                max_frontier = None
                analyzed_states = None

                if isinstance(raw_result, dict):
                    solution = raw_result.get("path")
                    max_frontier = raw_result.get("max_frontier")
                    analyzed_states = raw_result.get("analyzed_states")
                else:
                    solution = raw_result

                end_time = perf_counter()
                elapsed_seconds = end_time - computing_start_perf if computing_start_perf is not None else 0.0
                solution_quality = len(solution) if solution is not None else None
                
                # Write metrics
                if solution is not None:
                    solution_writer.write_run(
                        algorithm,
                        level_num,
                        heuristic,
                        solution,
                        elapsed_seconds,
                        maximum_memory=max_frontier,
                        analyzed_states=analyzed_states,
                        solution_quality=solution_quality,
                    )
                elif computation_result.timed_out:
                    print(f"Algorithm {algorithm} timed out after {TIMEOUT_SECONDS} seconds on level {level_num}")
                    solution_writer.write_run(algorithm, level_num, heuristic, None, elapsed_seconds, extra_metrics={"Status": "TIMEOUT"})
                    running = False  # Exit the game on timeout
                else:
                    print(f"No solution found for level {level_num} with {algorithm}")
                    solution_writer.write_run(
                        algorithm,
                        level_num,
                        heuristic,
                        None,
                        elapsed_seconds,
                        maximum_memory=max_frontier,
                        analyzed_states=analyzed_states,
                        solution_quality=solution_quality,
                    )
                
                # Transition to playing screen (unless timeout occurred)
                if not computation_result.timed_out:
                    play_title, play_title_rect, play_buttons, play_button_texts = setup_playing_screen(level_num, play_mode)
                    move_index = 0
                    level_move_count = 0
                    algorithm_computation_time_ms = int(elapsed_seconds * 1000)
                    level_start_time_ms = pygame.time.get_ticks()
                    level_completed_score = None
                    selected_tube_idx = None
                    last_ai_move_time = pygame.time.get_ticks()
                    current_state = GameState.PLAYING
            
        elif current_state == GameState.PLAYING:
            # AI move execution
            if play_mode == "ai" and solution and move_index < len(solution):
                current_time = pygame.time.get_ticks()
                if current_time - last_ai_move_time > ai_move_delay_ms:
                    source_idx, dest_idx = solution[move_index]
                    pour(board.tubes[source_idx], board.tubes[dest_idx])
                    move_index += 1
                    level_move_count += 1
                    last_ai_move_time = current_time

            draw_playing_screen(screen, board, play_title, play_title_rect, play_buttons, play_button_texts, selected_tube_idx)

            if board is not None and board.isSolved():
                elapsed_ms = pygame.time.get_ticks() - level_start_time_ms if level_start_time_ms is not None else 0
                total_elapsed_ms = elapsed_ms + algorithm_computation_time_ms if play_mode == "ai" else elapsed_ms
                initial_board = loadGame(level_num) if level_num is not None else None
                level_completed_score = calculate_win_score(
                    level_move_count,
                    total_elapsed_ms,
                    tube_count=len(board.tubes),
                    trapped_colors=count_trapped(initial_board) if initial_board is not None else None,
                    difficulty_score=calc_heuristic_advanced(initial_board) if initial_board is not None else None,
                )
                show_next_level_button = level_num is not None and level_num < len(available_levels)
                level_completed_title, level_completed_title_rect, level_completed_buttons, level_completed_button_texts, level_completed_stats = setup_level_completed_screen(
                    show_next=show_next_level_button,
                    score=level_completed_score,
                    moves=level_move_count,
                    elapsed_ms=total_elapsed_ms,
                    level_num=level_num,
                )
                current_state = GameState.LEVEL_COMPLETED

        elif current_state == GameState.LEVEL_COMPLETED:
            draw_level_completed_screen(
                screen,
                level_completed_title,
                level_completed_title_rect,
                level_completed_buttons,
                level_completed_button_texts,
                level_completed_stats,
            )

        # Update display
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()
