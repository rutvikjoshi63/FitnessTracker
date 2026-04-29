# Fitness Tracker

A personal fitness tracker built with Flask for daily protein/calorie intake tracking and workout logging.

## Features

- **Meal Logging** — Track meals with a built-in food database, search by category or name
- **Protein & Calorie Targets** — Day-type aware targets (training / rest / weekend)
- **Workout Logging** — Log workouts from templates or free-text input
- **Progress Tracking** — Daily logs stored as JSON, view history over time
- **Meal Planning** — Weekly meal plan reference

## Quick Start

### Prerequisites

- Python 3.10+
- pip

### Install & Run

```bash
cd tracker
pip install -r requirements.txt
python -c "from app import app; app.run(port=5001)"
```

Then open http://localhost:5001

### macOS Shortcut

Double-click `Fitness Tracker.command` to launch the app and open it in your browser automatically.

## Project Structure

```
FitnessTracker/
├── Fitness Tracker.command   # macOS launcher script
├── Meal_Plan.md              # Weekly meal plan reference
├── Progress_Log.md           # Progress journal
└── tracker/
    ├── app.py                # Flask app — routes & API
    ├── food_db.py            # Built-in food database
    ├── workouts.py           # Workout templates & parser
    ├── requirements.txt      # Python dependencies
    ├── logs/                 # Daily JSON logs (auto-created)
    ├── static/               # CSS
    └── templates/            # HTML templates
```

## Day Type Targets

| Day      | Protein | Calories |
|----------|---------|----------|
| Training | 190g    | 2300     |
| Rest     | 190g    | 2050     |
| Weekend  | 190g    | 2300     |

## Tech Stack

- **Backend**: Flask (Python)
- **Storage**: JSON files (no database needed)
- **Frontend**: Server-rendered HTML + CSS
