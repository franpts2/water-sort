from dataclasses import dataclass


@dataclass(frozen=True)
class ScoreBreakdown:
    total_score: int
    move_score: int
    time_score: int


def _clamp(value: float, minimum: float, maximum: float) -> float:
    return max(minimum, min(maximum, value))


def calculate_win_score(moves: int | None = None, elapsed_ms: int | None = None) -> int:
    """Compute a win score from moves and time.

    The score is in the range [0, 1000].
    - Fewer moves produces a higher move component.
    - Less time produces a higher time component.
    """
    breakdown = calculate_win_score_breakdown(moves=moves, elapsed_ms=elapsed_ms)
    return breakdown.total_score


def calculate_win_score_breakdown(moves: int | None = None, elapsed_ms: int | None = None) -> ScoreBreakdown:
    move_count = max(0, moves if moves is not None else 0)
    elapsed_seconds = max(0.0, (elapsed_ms if elapsed_ms is not None else 0) / 1000.0)

    # Diminishing returns curve so score remains meaningful for hard levels.
    move_component = int(round(550 / (1 + 0.08 * move_count)))
    time_component = int(round(450 / (1 + elapsed_seconds / 120)))

    move_component = int(_clamp(move_component, 0, 550))
    time_component = int(_clamp(time_component, 0, 450))

    return ScoreBreakdown(
        total_score=move_component + time_component,
        move_score=move_component,
        time_score=time_component,
    )
