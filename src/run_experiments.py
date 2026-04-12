import time
import statistics
import multiprocessing
import csv
from pathlib import Path

# Import your game logic
from game.levels import LevelParser
from game.state import Board, Tube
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

# Configuration
NUM_RUNS = 3
TIMEOUT_SECONDS = 120  # 2 minutes per run
LEVELS_TO_TEST = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15] # Adjust these to sample easy, medium, and hard levels
OUTPUT_FILE = Path(__file__).parent.parent / "data" / "experimental_results.csv"

ALGORITHMS_NO_HEURISTIC = ["DFS", "BFS", "UCS", "IDDFS"]
ALGORITHMS_WITH_HEURISTIC = ["A*", "WEIGHTED A*", "GREEDY", "IDA*", "SMA*"]
HEURISTICS = {"SIMPLE": calc_heuristic_simple, "ADVANCED": calc_heuristic_advanced}

def load_game(level_id):
    """Loads a fresh board for the given level."""
    parser = LevelParser(Path(__file__).parent.parent / "data" / "levels.json")
    game_levels = parser.parse()
    tup_data = game_levels[level_id].start
    return Board([Tube(t) for t in tup_data])

def worker(algo_name, heur_name, level_id, return_dict):
    """Worker process to run the algorithm safely so it can be killed if it times out."""
    board = load_game(level_id)
    heuristic_func = HEURISTICS.get(heur_name)
    
    start_time = time.perf_counter()
    try:
        if algo_name == "DFS": res = dfs_solve(board)
        elif algo_name == "BFS": res = bfs_solve(board)
        elif algo_name == "UCS": res = ucs_solve(board)
        elif algo_name == "IDDFS": res = iddfs_solve(board)
        elif algo_name == "A*": res = a_star_solve(board, heuristic_func)
        elif algo_name == "WEIGHTED A*": res = weighted_a_star_solve(board, heuristic_func)
        elif algo_name == "GREEDY": res = greedy_solve(board, heuristic_func)
        elif algo_name == "IDA*": res = ida_star_solve(board, heuristic_func)
        elif algo_name == "SMA*": res = sma_star_solve(board, heuristic_func)
        else: res = None

        end_time = time.perf_counter()
        
        return_dict['time'] = end_time - start_time
        if isinstance(res, dict) and res.get("path") is not None:
            return_dict['solution_length'] = len(res["path"])
            return_dict['max_frontier'] = res.get("max_frontier", 0)
            return_dict['analyzed_states'] = res.get("analyzed_states", 0)
            return_dict['success'] = True
        else:
            return_dict['success'] = False
            
    except Exception as e:
        return_dict['success'] = False
        return_dict['error'] = str(e)

def run_experiment_safely(algo_name, heur_name, level_id):
    """Runs an experiment with a strict process timeout."""
    manager = multiprocessing.Manager()
    return_dict = manager.dict()
    return_dict['success'] = False # Default
    
    p = multiprocessing.Process(target=worker, args=(algo_name, heur_name, level_id, return_dict))
    p.start()
    p.join(TIMEOUT_SECONDS)
    
    if p.is_alive():
        print(f"  [TIMEOUT] {algo_name} on Level {level_id} exceeded {TIMEOUT_SECONDS}s")
        p.terminate()
        p.join()
        return None  # Represents a timeout
        
    return dict(return_dict) if return_dict['success'] else None

def main():
    results = []
    
    # Generate all test configurations
    configs = []
    for level in LEVELS_TO_TEST: # MAKE SURE THIS LIST IS SORTED LOW TO HIGH!
        for algo in ALGORITHMS_NO_HEURISTIC:
            configs.append((level, algo, "N/A"))
        for algo in ALGORITHMS_WITH_HEURISTIC:
            for heur in HEURISTICS.keys():
                configs.append((level, algo, heur))

    print(f"Starting experiments. Total configurations to test: {len(configs)}")
    
    # NEW: Track configurations that completely failed so we can skip them on harder levels
    disqualified_configs = set() 
    
    for level, algo, heur in configs:
        config_key = (algo, heur)
        
        # NEW: Skip if it already failed an easier level
        if config_key in disqualified_configs:
            print(f"\nSkipping: Level {level} | {algo} | Heuristic: {heur} (Failed on easier level)")
            results.append({
                "Level": level, "Algorithm": algo, "Heuristic": heur,
                "Success_Rate(%)": 0.0, "Avg_Time(s)": 0.0, "StdDev_Time": 0.0,
                "Avg_Moves": 0.0, "Avg_Max_Memory": 0.0, "Avg_Nodes_Expanded": 0.0,
                "StdDev_Nodes": 0.0, "Nodes_Per_Sec": 0.0
            })
            continue

        print(f"\nTesting: Level {level} | {algo} | Heuristic: {heur}")
        
        times, moves, frontiers, states = [], [], [], []
        successes = 0
        
        for run in range(NUM_RUNS):
            res = run_experiment_safely(algo, heur, level)
            
            if res:
                successes += 1
                times.append(res['time'])
                moves.append(res['solution_length'])
                frontiers.append(res['max_frontier'])
                states.append(res['analyzed_states'])
                print(f"  Run {run+1}/{NUM_RUNS}: Solved in {res['time']:.3f}s")
            else:
                print(f"  Run {run+1}/{NUM_RUNS}: FAILED or TIMEOUT")
                
        success_rate = (successes / NUM_RUNS) * 100

        # NEW: If it couldn't solve it even once, disqualify it from future levels
        if success_rate == 0.0:
            print(f"  -> Disqualifying {algo} ({heur}) from harder levels due to 0% success.")
            disqualified_configs.add(config_key)

        # Aggregate results
        if successes > 0:
            avg_time = statistics.mean(times)
            avg_moves = statistics.mean(moves)
            avg_frontier = statistics.mean(frontiers)
            avg_states = statistics.mean(states)
            
            std_time = statistics.stdev(times) if successes > 1 else 0.0
            std_states = statistics.stdev(states) if successes > 1 else 0.0
            nodes_per_sec = avg_states / avg_time if avg_time > 0 else 0
        else:
            avg_time = avg_moves = avg_frontier = avg_states = std_time = std_states = nodes_per_sec = 0

        results.append({
            "Level": level,
            "Algorithm": algo,
            "Heuristic": heur,
            "Success_Rate(%)": success_rate,
            "Avg_Time(s)": round(avg_time, 6),
            "StdDev_Time": round(std_time, 6),
            "Avg_Moves": round(avg_moves, 1),
            "Avg_Max_Memory": round(avg_frontier, 1),
            "Avg_Nodes_Expanded": round(avg_states, 1),
            "StdDev_Nodes": round(std_states, 1),
            "Nodes_Per_Sec": round(nodes_per_sec, 1)
        })

    # Write to CSV
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_FILE, 'w', newline='') as csvfile:
        fieldnames = results[0].keys()
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for row in results:
            writer.writerow(row)
            
    print(f"\nExperiments complete! Data saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    main() 