"""
Workout Tracker — Parser & Predefined Templates
Parses free-form workout text into structured exercise data.
"""

import re

TEMPLATES = {
    "legs": [
        "Bike: 5-10 min",
        "Squat: 3x4-6",
        "RDL: 3x8-15",
        "Weighted lunges: 2-3x20 strides",
        "Single leg extension: 3x10 each",
        "Single leg lying curl: 3x8+4",
        "Seated calf raises: 3x20",
    ],
    "push": [
        "Bench press: 4x4-6",
        "Incline DB fly: 3x12-15",
        "Standing DB press: 4x10-12",
        "Egyptian lateral raise: 4x12-15",
        "Tricep pressdown: 4x12-15",
        "Tricep overhead: 4x12-15",
        "Oblique work",
    ],
    "pull": [
        "Barbell rows: 4x6-10",
        "Lat pulldown: 3x8-12",
        "Face pulls: 3x15-20",
        "Barbell curls: 3x8-12",
        "Rear delt fly: 3x12-15",
    ],
}


def parse_workout_text(raw_text: str) -> list[dict]:
    """
    Parse free-form workout text into structured exercise data.

    Handles formats like:
      Squat: 135x6, 155x6, 175x4
      Seated calves: 50x18, 50x18, 50x15
      Bench press: 185x5, 185x5, 185x4, 185x3
      Bike: 10 min

    Returns list of:
      {"name": str, "sets": [{"weight": float, "reps": int}, ...]}
    """
    lines = [line.strip() for line in raw_text.strip().split("\n") if line.strip()]
    exercises = []

    for line in lines:
        # Split on colon to separate exercise name from set data
        if ":" in line:
            name, set_data = line.split(":", 1)
            name = name.strip()
            set_data = set_data.strip()
        else:
            name = line.strip()
            set_data = ""

        sets = []
        if set_data:
            # Split set entries by comma
            entries = [e.strip() for e in set_data.split(",")]
            for entry in entries:
                parsed_set = _parse_set_entry(entry)
                if parsed_set:
                    sets.append(parsed_set)

        exercises.append({"name": name, "sets": sets})

    return exercises


def _parse_set_entry(entry: str) -> dict | None:
    """
    Parse a single set entry like '135x6', '50x18', '185 x 5', 'BW x 10'.
    Returns {"weight": float, "reps": int} or None if unparseable.
    """
    entry = entry.strip()

    # Match patterns: 135x6, 135 x 6, 135X6
    match = re.match(r"(\d+\.?\d*)\s*[xX]\s*(\d+)", entry)
    if match:
        return {"weight": float(match.group(1)), "reps": int(match.group(2))}

    # Match bodyweight: BW x 10, BWx10
    match = re.match(r"[Bb][Ww]\s*[xX]\s*(\d+)", entry)
    if match:
        return {"weight": 0, "reps": int(match.group(1))}

    # Match just reps (no weight): "10", "12"
    match = re.match(r"^(\d+)$", entry)
    if match:
        return {"weight": 0, "reps": int(match.group(1))}

    return None
