from dataclasses import dataclass


@dataclass(frozen=True)
class ScoreBreakdown:
    total_score: int
    move_score: int
    time_score: int
    tube_bonus: int
    trapped_bonus: int
    difficulty_bonus: int


def _clamp(value: float, minimum: float, maximum: float) -> float:
    return max(minimum, min(maximum, value))


def calculate_win_score(
    moves: int | None = None,
    elapsed_ms: int | None = None,
    tube_count: int | None = None,
    trapped_colors: int | None = None,
    difficulty_score: int | None = None,
) -> int:
    """Compute a win score from moves and time.

    The score is in the range [0, 1000].
    - Fewer moves produces a higher move component.
    - Less time produces a higher time component.
    """
    breakdown = calculate_win_score_breakdown(
        moves=moves,
        elapsed_ms=elapsed_ms,
        tube_count=tube_count,
        trapped_colors=trapped_colors,
        difficulty_score=difficulty_score,
    )
    return breakdown.total_score


def calculate_win_score_breakdown(
    moves: int | None = None,
    elapsed_ms: int | None = None,
    tube_count: int | None = None,
    trapped_colors: int | None = None,
    difficulty_score: int | None = None,
) -> ScoreBreakdown:
    move_count = max(0, moves if moves is not None else 0)
    elapsed_seconds = max(0.0, (elapsed_ms if elapsed_ms is not None else 0) / 1000.0)
    tubes = max(4, tube_count if tube_count is not None else 4)
    trapped = max(0, trapped_colors if trapped_colors is not None else 0)
    difficulty = max(0, difficulty_score if difficulty_score is not None else 0)

    # Base score rewards solving efficiently.
    move_component = int(round(420 / (1 + 0.08 * move_count)))
    time_component = int(round(300 / (1 + elapsed_seconds / 120)))
    tube_bonus = min(120, max(0, tubes - 4) * 18)
    trapped_bonus = min(120, trapped * 18)
    difficulty_bonus = min(160, int(round(difficulty * 0.8)))

    move_component = int(_clamp(move_component, 0, 420))
    time_component = int(_clamp(time_component, 0, 300))

    total_score = move_component + time_component + tube_bonus + trapped_bonus + difficulty_bonus
    return ScoreBreakdown(
        total_score=min(1000, total_score),
        move_score=move_component,
        time_score=time_component,
        tube_bonus=tube_bonus,
        trapped_bonus=trapped_bonus,
        difficulty_bonus=difficulty_bonus,
    )
