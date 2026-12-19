"""Elderly fall-risk home audit. Educational checklist, not a medical assessment."""
HAZARDS = {  # hazard: (room, weight, fix, cost band)
    "no bathroom grab bars": ("Bathroom", 10, "Install SS grab bars near WC/shower", "Rs 1,500-4,000"),
    "slippery bathroom floor": ("Bathroom", 9, "Anti-skid tiles/mat, keep floor dry", "Rs 500-6,000"),
    "loose rugs": ("Living", 7, "Remove or tape down rugs", "Free-Rs 500"),
    "dim hallway light": ("Hallway", 7, "Bright LED + night lamp", "Rs 300-1,500"),
    "no stair handrail": ("Stairs", 10, "Install handrail both sides", "Rs 3,000-10,000"),
    "cords across walkway": ("Living", 6, "Route cords along walls", "Free-Rs 800"),
    "low unstable stool use": ("Kitchen", 6, "Stable step stool with handle", "Rs 800-2,000"),
    "bed too low/high": ("Bedroom", 5, "Adjust bed height, bedside lamp", "Rs 500-3,000"),
    "cluttered pathway": ("All", 6, "Clear 90 cm wide pathways", "Free"),
    "no footwear grip": ("All", 5, "Firm anti-skid chappals/shoes", "Rs 500-1,500"),
}
PERSONAL = {"poor vision": 8, "dizziness medicines": 8, "uses walker": 6,
            "previous fall": 10, "weak legs": 7, "night bathroom trips": 5}

def audit(present_hazards, personal_factors):
    unknown = [h for h in present_hazards if h not in HAZARDS]
    if unknown: raise ValueError(f"unknown hazards: {unknown}")
    home_score = sum(HAZARDS[h][1] for h in present_hazards)
    personal_score = sum(PERSONAL.get(f, 0) for f in personal_factors)
    total = home_score + personal_score
    level = "Low" if total < 15 else "Moderate" if total < 30 else "High" if total < 45 else "Very high"
    fixes = sorted(present_hazards, key=lambda h: -HAZARDS[h][1])
    return {"home_score": home_score, "personal_score": personal_score,
            "total": total, "level": level, "fixes": fixes}

def score_after_fixes(present_hazards, personal_factors, fixed):
    remaining = [h for h in present_hazards if h not in fixed]
    return audit(remaining, personal_factors)

def demo():
    hazards = ["no bathroom grab bars", "slippery bathroom floor", "loose rugs",
               "dim hallway light", "cords across walkway", "no footwear grip"]
    factors = ["poor vision", "night bathroom trips"]
    result = audit(hazards, factors)
    print("=== Elderly Fall Risk Home Audit ===")
    print(f"Home score {result['home_score']}, personal {result['personal_score']}, "
          f"total {result['total']} -> {result['level']} risk")
    print("Fix in this order:")
    for hazard in result["fixes"]:
        room, weight, fix, cost = HAZARDS[hazard]
        print(f"  [{room}] {hazard} (weight {weight}): {fix} ({cost})")
    improved = score_after_fixes(hazards, factors, result["fixes"][:3])
    print(f"After top-3 fixes: total {improved['total']} -> {improved['level']} risk")
    print("- Add strength/balance exercises and review medicines with the doctor.")
    print("- Keep a phone/bell within reach at bed and bathroom.")

if __name__ == "__main__":
    demo()


# ---------------------------------------------------------------------------
# Practical checklist and reporting helpers
# ---------------------------------------------------------------------------
CHECKLIST = [
    "Grab bars in bathroom first",
    "Bright lights and night lamps",
    "Remove loose rugs and cords",
    "Anti-skid footwear always",
    "Review medicines causing dizziness",
]

def print_checklist():
    """Print the practical checklist for this tool."""
    print("\nPractical checklist:")
    for index, item in enumerate(CHECKLIST, start=1):
        print(f"  {index}. {item}")

def checklist_progress(done_indexes):
    """Return completion percentage for checklist items marked done."""
    if not CHECKLIST:
        return 100.0
    done = {i for i in done_indexes if 1 <= i <= len(CHECKLIST)}
    return len(done) / len(CHECKLIST) * 100

def validate_positive(label, value):
    """Shared validation helper for future extensions of this tool."""
    if value is None or value <= 0:
        raise ValueError(f"{label} must be positive")
    return value

if __name__ == "__main__":
    print_checklist()
    print(f"Checklist progress (first 2 done): {checklist_progress([1, 2]):.0f}%")
