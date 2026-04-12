#!/usr/bin/env python3
"""
Batch script to run all algorithms with all heuristics on all levels.
Results are written to data/algorithm_metrics_x.txt (where x is the level number)
"""

from pathlib import Path
from time import perf_counter
from typing import Optional, List, Tuple
import sys
import signal
from contextlib import contextmanager

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent / "src"))

# Increase recursion limit to handle deeper searches
sys.setrecursionlimit(10000)

# Timeout configuration (3 minutes)
TIMEOUT_SECONDS = 180

class TimeoutException(Exception):
    """Exception raised when a timeout occurs"""
    pass

@contextmanager
def timeout_handler(seconds):
    """Context manager for handling timeouts using signals"""
    def signal_handler(signum, frame):
        raise TimeoutException(f"Timeout after {seconds} seconds")
    
    # Set the signal handler and alarm
    signal.signal(signal.SIGALRM, signal_handler)
    signal.alarm(seconds)
    try:
        yield
    finally:
        # Disable the alarm
        signal.alarm(0)

from game.levels import LevelParser
from game.state import Board, Tube
from game.moves import pour
from ai.dfs import dfs_solve
from ai.bfs import bfs_solve
from ai.ucs import ucs_solve
from ai.a_star import a_star_solve
from ai.weighted_a_star import weighted_a_star_solve
from ai.greedy import greedy_solve
from ai.ida_star import ida_star_solve
from ai.sma_star import sma_star_solve
from ai.heuristics import calc_heuristic_simple, calc_heuristic_advanced
from ai.solution_writer import SolutionWriter


def loadGame(level_data: tuple) -> Board:
    """Convert level data to Board object"""
    tupData = level_data
    myTubes = []

    for tube_array in tupData:
        myTubes.append(Tube(list(tube_array)))

    return Board(myTubes)


def run_batch():
    """Run all algorithms on all levels with all heuristics"""
    
    data_dir = Path(__file__).parent / "data"
    metrics_dir = data_dir
    
    # Parse levels
    level_parser = LevelParser(data_dir / "levels.json")
    levels = level_parser.get_all_levels()
    
    # Initialize solution writer (pass directory, not file)
    solution_writer = SolutionWriter(metrics_dir)
    
    # Define algorithms without heuristics (non-heuristic algorithms)
    non_heuristic_algorithms = [
        ("DFS", dfs_solve),
        ("BFS", bfs_solve),
        ("UNIFORM COST SEARCH", ucs_solve),
    ]
    
    # Define algorithms with heuristics
    heuristic_algorithms = [
        ("GREEDY", greedy_solve),
        ("A*", a_star_solve),
        ("WEIGHTED A*", weighted_a_star_solve),
        ("IDA*", ida_star_solve),
        ("SMA*", sma_star_solve),
    ]
    
    # Define heuristics
    heuristics = [
        ("SIMPLE", calc_heuristic_simple),
        ("ADVANCED", calc_heuristic_advanced),
    ]
    
    total_runs = 0
    completed_runs = 0
    
    # Calculate total runs for progress tracking
    # 3 non-heuristic algorithms + 5 heuristic algorithms × 2 heuristics = 13 runs per level
    total_runs = len(levels) * (len(non_heuristic_algorithms) + len(heuristic_algorithms) * len(heuristics))
    
    print(f"Starting batch run: {total_runs} total algorithm runs across {len(levels)} levels")
    print(f"Timeout per algorithm: {TIMEOUT_SECONDS} seconds ({TIMEOUT_SECONDS // 60} minutes)")
    print(f"Results will be written to: {metrics_dir}/algorithm_metrics_X.txt\n")
    
    # Run all algorithms
    print("=" * 60)
    print("Running all algorithms by level...")
    print("=" * 60)
    
    for level in sorted(levels.keys()):
        print(f"\nLevel {level}/{len(levels)}")
        
        # Run non-heuristic algorithms
        for algo_name, algo_func in non_heuristic_algorithms:
            completed_runs += 1
            progress = f"[{completed_runs}/{total_runs}]"
            print(f"  {progress} {algo_name}...", end=" ", flush=True)
            
            try:
                # Reset board for each run
                board = loadGame(levels[level].start)
                
                start_time = perf_counter()
                with timeout_handler(TIMEOUT_SECONDS):
                    path = algo_func(board)
                elapsed = perf_counter() - start_time
                
                solution_writer.write_run(
                    algorithm=algo_name,
                    level=level,
                    heuristic=None,
                    path=path,
                    elapsed_seconds=elapsed,
                )
                
                status = "SOLVED" if path else "UNSOLVED"
                print(f"✓ {status} ({elapsed:.4f}s)")
            except TimeoutException:
                elapsed = perf_counter() - start_time
                print(f"⏱ TIMEOUT ({elapsed:.4f}s)")
                # Write timeout run to metrics
                try:
                    solution_writer.write_run(
                        algorithm=algo_name,
                        level=level,
                        heuristic=None,
                        path=None,
                        elapsed_seconds=elapsed,
                        extra_metrics={"Status": "TIMEOUT"},
                    )
                except:
                    pass
            except Exception as e:
                elapsed = perf_counter() - start_time
                print(f"✗ ERROR: {type(e).__name__}")
                # Still write the failed run (with None path and 0 elapsed time)
                try:
                    solution_writer.write_run(
                        algorithm=algo_name,
                        level=level,
                        heuristic=None,
                        path=None,
                        elapsed_seconds=elapsed,
                        extra_metrics={"Error": str(type(e).__name__)},
                    )
                except:
                    pass
        
        # Run heuristic algorithms
        for algo_name, algo_func in heuristic_algorithms:
            for heur_name, heur_func in heuristics:
                completed_runs += 1
                progress = f"[{completed_runs}/{total_runs}]"
                print(f"  {progress} {algo_name} ({heur_name})...", end=" ", flush=True)
                
                try:
                    # Reset board for each run
                    board = loadGame(levels[level].start)
                    
                    start_time = perf_counter()
                    with timeout_handler(TIMEOUT_SECONDS):
                        path = algo_func(board, heur_func)
                    elapsed = perf_counter() - start_time
                    
                    solution_writer.write_run(
                        algorithm=algo_name,
                        level=level,
                        heuristic=heur_name,
                        path=path,
                        elapsed_seconds=elapsed,
                    )
                    
                    status = "SOLVED" if path else "UNSOLVED"
                    print(f"✓ {status} ({elapsed:.4f}s)")
                except TimeoutException:
                    elapsed = perf_counter() - start_time
                    print(f"⏱ TIMEOUT ({elapsed:.4f}s)")
                    # Write timeout run to metrics
                    try:
                        solution_writer.write_run(
                            algorithm=algo_name,
                            level=level,
                            heuristic=heur_name,
                            path=None,
                            elapsed_seconds=elapsed,
                            extra_metrics={"Status": "TIMEOUT"},
                        )
                    except:
                        pass
                except Exception as e:
                    elapsed = perf_counter() - start_time
                    print(f"✗ ERROR: {type(e).__name__}")
                    # Still write the failed run (with None path and 0 elapsed time)
                    try:
                        solution_writer.write_run(
                            algorithm=algo_name,
                            level=level,
                            heuristic=heur_name,
                            path=None,
                            elapsed_seconds=elapsed,
                            extra_metrics={"Error": str(type(e).__name__)},
                        )
                    except:
                        pass
    
    print("\n" + "=" * 60)
    print(f"Batch run completed! Results written to {metrics_dir}/algorithm_metrics_X.txt")
    print("=" * 60)


if __name__ == "__main__":
    run_batch()
