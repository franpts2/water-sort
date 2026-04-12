from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Tuple


class SolutionWriter:
    def __init__(self, output_dir: Path):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def write_run(
        self,
        algorithm: str,
        level: int,
        heuristic: Optional[str],
        path: Optional[List[Tuple[int, int]]],
        elapsed_seconds: float,
        maximum_memory: Optional[int] = None,
        analyzed_states: Optional[int] = None,
        solution_quality: Optional[int] = None,
        extra_metrics: Optional[Dict[str, str]] = None,
    ) -> None:
        # Create level-specific filename
        output_file = self.output_dir / f"algorithm_metrics_{level}.txt"
        
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        solved = path is not None
        move_count = len(path) if path is not None else 0
        quality_value = solution_quality if solution_quality is not None else (move_count if solved else None)

        lines = [
            "=" * 64,
            f"Timestamp: {timestamp}",
            f"Algorithm: {algorithm}",
            f"Level: {level}",
            f"Heuristic: {heuristic if heuristic is not None else 'N/A'}",
            f"Solved: {solved}",
            f"Move count: {move_count}",
            f"Elapsed time (s): {elapsed_seconds:.6f}",
            f"Maximum Memory (states in frontier): {maximum_memory if maximum_memory is not None else 'N/A'}",
            f"Analyzed States (nodes expanded): {analyzed_states if analyzed_states is not None else 'N/A'}",
            f"Solution Quality (moves in winning path): {quality_value if quality_value is not None else 'N/A'}",
        ]

        if extra_metrics:
            for key, value in extra_metrics.items():
                lines.append(f"{key}: {value}")

        if path is None:
            lines.append("Path: None")
        else:
            lines.append("Path:")
            for idx, (source, dest) in enumerate(path, 1):
                lines.append(f"  {idx}. {source} -> {dest}")

        lines.append("")

        with output_file.open("a", encoding="utf-8") as file:
            file.write("\n".join(lines))
