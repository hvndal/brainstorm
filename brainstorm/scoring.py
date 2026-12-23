from typing import Any

WEIGHTS = {
    "demand": 0.25,
    "competition": 0.20,
    "monetization": 0.20,
    "differentiation": 0.20,
    "strategic_fit": 0.15,
}
MIN_TOTAL = 7.0
MIN_CATEGORY = 4.0


def normalize_score(value: Any) -> float:
    try:
        number = float(value)
    except (TypeError, ValueError):
        return 0.0
    return max(0.0, min(10.0, number))


def weak_reasons(score: dict[str, Any]) -> list[str]:
    reasons = []
    if score["total"] < MIN_TOTAL:
        reasons.append(f"Total score {score['total']:.2f} is below {MIN_TOTAL:.2f}")
    for category, value in score["categories"].items():
        if value < MIN_CATEGORY:
            reasons.append(f"{category} score {value:.2f} is below {MIN_CATEGORY:.2f}")
    return reasons


def score_niche(scores: dict[str, Any]) -> dict[str, Any]:
    categories = {name: normalize_score(scores.get(name)) for name in WEIGHTS}
    total = round(sum(categories[name] * weight for name, weight in WEIGHTS.items()), 2)
    score = {
        "categories": categories,
        "total": total,
        "weights": WEIGHTS,
        "minimum_total": MIN_TOTAL,
        "minimum_category": MIN_CATEGORY,
    }
    score["weak_reasons"] = weak_reasons(score)
    return score
