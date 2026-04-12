from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Tuple


class SolutionWriter:
    def __init__(self, output_file: Path):
        self.output_file = output_file
        self.output_file.parent.mkdir(parents=True, exist_ok=True)

    def write_run(
        self,
        algorithm: str,
        level: int,
        heuristic: Optional[str],
        path: Optional[List[Tuple[int, int]]],
        elapsed_seconds: float,
        extra_metrics: Optional[Dict[str, str]] = None,
    ) -> None:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        solved = path is not None
        move_count = len(path) if path is not None else 0

        lines = [
            "=" * 64,
            f"Timestamp: {timestamp}",
            f"Algorithm: {algorithm}",
            f"Level: {level}",
            f"Heuristic: {heuristic if heuristic is not None else 'N/A'}",
            f"Solved: {solved}",
            f"Move count: {move_count}",
            f"Elapsed time (s): {elapsed_seconds:.6f}",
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

        with self.output_file.open("a", encoding="utf-8") as file:
            file.write("\n".join(lines))
