"""
Protein Tracker — Flask App
Tracks daily protein/calorie intake against targets.
"""

import json
import os
import uuid
from datetime import datetime, date

from flask import Flask, render_template, request, jsonify

from food_db import FOODS, FOODS_BY_ID, CATEGORIES, lookup_popular_food
from workouts import TEMPLATES, parse_workout_text

app = Flask(__name__)

LOGS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs")
os.makedirs(LOGS_DIR, exist_ok=True)

# Day type targets
TARGETS = {
    "training": {"protein": 190, "calories": 2300},
    "rest": {"protein": 190, "calories": 2050},
    "weekend": {"protein": 190, "calories": 2300},
}


def _log_path(dt: str) -> str:
    return os.path.join(LOGS_DIR, f"{dt}.json")


def _default_day_type(dt: str) -> str:
    d = date.fromisoformat(dt)
    return "weekend" if d.weekday() >= 5 else "training"


def _load_log(dt: str) -> dict:
    path = _log_path(dt)
    if os.path.exists(path):
        with open(path, "r") as f:
            return json.load(f)
    day_type = _default_day_type(dt)
    targets = TARGETS[day_type]
    return {
        "date": dt,
        "day_type": day_type,
        "target_protein": targets["protein"],
        "target_calories": targets["calories"],
        "entries": [],
    }


def _save_log(log: dict) -> None:
    path = _log_path(log["date"])
    with open(path, "w") as f:
        json.dump(log, f, indent=2)


def _today() -> str:
    return date.today().isoformat()


# ── Routes ──────────────────────────────────────────────────────────


@app.route("/")
def index():
    dt = request.args.get("date", _today())
    log = _load_log(dt)
    return render_template("index.html", log=log, categories=CATEGORIES)


@app.route("/api/foods")
def search_foods():
    q = request.args.get("q", "").lower().strip()
    cat = request.args.get("category", "").strip()
    if not q and not cat:
        return jsonify(FOODS)
    results = FOODS
    if cat:
        results = [f for f in results if f["category"] == cat]
    if q:
        results = [
            f for f in results
            if q in f["name"].lower() or q in f["category"].lower()
        ]
    return jsonify(results)


@app.route("/api/log")
def get_log():
    dt = request.args.get("date", _today())
    return jsonify(_load_log(dt))


@app.route("/api/log", methods=["POST"])
def add_entry():
    data = request.get_json()
    dt = data.get("date", _today())
    log = _load_log(dt)

    food_id = data.get("food_id")
    quantity = max(1, int(data.get("quantity", 1)))

    if food_id and food_id in FOODS_BY_ID:
        food = FOODS_BY_ID[food_id]
        name = food["name"]
        protein = food["protein"] * quantity
        calories = food["calories"] * quantity
        if quantity > 1:
            name = f"{name} x{quantity}"
    else:
        name = data.get("custom_name", "Custom Item")
        protein = float(data.get("protein", 0))
        calories = float(data.get("calories", 0))

    entry = {
        "id": str(uuid.uuid4()),
        "name": name,
        "protein": round(protein, 1),
        "calories": round(calories, 1),
        "time": datetime.now().strftime("%H:%M"),
    }

    updated_entries = log["entries"] + [entry]
    updated_log = {**log, "entries": updated_entries}
    _save_log(updated_log)
    return jsonify(updated_log)


@app.route("/api/log/<entry_id>", methods=["DELETE"])
def delete_entry(entry_id):
    dt = request.args.get("date", _today())
    log = _load_log(dt)
    updated_entries = [e for e in log["entries"] if e["id"] != entry_id]
    updated_log = {**log, "entries": updated_entries}
    _save_log(updated_log)
    return jsonify(updated_log)


@app.route("/api/day-type", methods=["POST"])
def set_day_type():
    data = request.get_json()
    dt = data.get("date", _today())
    day_type = data.get("day_type", "training")
    if day_type not in TARGETS:
        return jsonify({"error": f"Invalid day type: {day_type}"}), 400

    log = _load_log(dt)
    targets = TARGETS[day_type]
    updated_log = {
        **log,
        "day_type": day_type,
        "target_protein": targets["protein"],
        "target_calories": targets["calories"],
    }
    _save_log(updated_log)
    return jsonify(updated_log)


@app.route("/api/lookup")
def lookup_food():
    """Look up a food name in the popular foods dictionary."""
    q = request.args.get("q", "").strip()
    if len(q) < 2:
        return jsonify(None)
    result = lookup_popular_food(q)
    return jsonify(result)


@app.route("/api/history/<dt>")
def get_history(dt):
    return jsonify(_load_log(dt))


# ── Workout Routes ─────────────────────────────────────────────────


def _workout_log_path(dt: str) -> str:
    return os.path.join(LOGS_DIR, f"workout-{dt}.json")


def _load_workout_log(dt: str) -> dict:
    path = _workout_log_path(dt)
    if os.path.exists(path):
        with open(path, "r") as f:
            return json.load(f)
    return {
        "date": dt,
        "workout_type": None,
        "steps": 0,
        "exercises": [],
    }


def _save_workout_log(log: dict) -> None:
    path = _workout_log_path(log["date"])
    with open(path, "w") as f:
        json.dump(log, f, indent=2)


@app.route("/api/workout")
def get_workout():
    dt = request.args.get("date", _today())
    return jsonify(_load_workout_log(dt))


@app.route("/api/workout", methods=["POST"])
def save_workout():
    data = request.get_json()
    dt = data.get("date", _today())
    raw_text = data.get("text", "")
    workout_type = data.get("workout_type")

    log = _load_workout_log(dt)

    if raw_text:
        parsed = parse_workout_text(raw_text)
        updated_exercises = log["exercises"] + parsed
    else:
        updated_exercises = log["exercises"]

    updated_log = {
        **log,
        "exercises": updated_exercises,
        "workout_type": workout_type or log["workout_type"],
    }
    _save_workout_log(updated_log)
    return jsonify(updated_log)


@app.route("/api/workout/steps", methods=["POST"])
def save_steps():
    data = request.get_json()
    dt = data.get("date", _today())
    steps = max(0, int(data.get("steps", 0)))

    log = _load_workout_log(dt)
    updated_log = {**log, "steps": steps}
    _save_workout_log(updated_log)
    return jsonify(updated_log)


@app.route("/api/workout/exercises")
def list_exercises():
    """Return all unique exercise names from all workout logs."""
    exercises = set()
    for filename in os.listdir(LOGS_DIR):
        if filename.startswith("workout-") and filename.endswith(".json"):
            path = os.path.join(LOGS_DIR, filename)
            with open(path, "r") as f:
                log = json.load(f)
            for ex in log.get("exercises", []):
                exercises.add(ex["name"])
    return jsonify(sorted(exercises))


@app.route("/api/workout/trends")
def get_trends():
    """Return historical data for an exercise (weight/reps over time)."""
    exercise_name = request.args.get("exercise", "").strip().lower()
    if not exercise_name:
        return jsonify([])

    data_points = []
    for filename in sorted(os.listdir(LOGS_DIR)):
        if not (filename.startswith("workout-") and filename.endswith(".json")):
            continue
        path = os.path.join(LOGS_DIR, filename)
        with open(path, "r") as f:
            log = json.load(f)
        for ex in log.get("exercises", []):
            if ex["name"].lower() == exercise_name:
                sets = ex.get("sets", [])
                if sets:
                    max_weight = max(s["weight"] for s in sets)
                    total_volume = sum(s["weight"] * s["reps"] for s in sets)
                    total_reps = sum(s["reps"] for s in sets)
                    data_points.append({
                        "date": log["date"],
                        "max_weight": max_weight,
                        "total_volume": total_volume,
                        "total_reps": total_reps,
                        "sets": len(sets),
                    })

    return jsonify(data_points)


@app.route("/api/workout/templates")
def get_templates():
    return jsonify(TEMPLATES)


@app.route("/api/workout/<int:exercise_index>", methods=["DELETE"])
def delete_exercise(exercise_index):
    dt = request.args.get("date", _today())
    log = _load_workout_log(dt)
    exercises = log.get("exercises", [])
    if 0 <= exercise_index < len(exercises):
        updated_exercises = exercises[:exercise_index] + exercises[exercise_index + 1:]
        updated_log = {**log, "exercises": updated_exercises}
        _save_workout_log(updated_log)
        return jsonify(updated_log)
    return jsonify(log)


if __name__ == "__main__":
    app.run(debug=True, port=5001)
