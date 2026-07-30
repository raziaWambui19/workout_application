# Workout API

A simple Flask API for managing workouts, exercises, and workout-exercise associations.

## Requirements

- Python 3.11+
- pipenv

## Setup

Install dependencies:

```bash
pipenv install
```

Activate the virtual environment:

```bash
pipenv shell
```

## Run the app

Start the Flask server with:

```bash
 pipenv run python -m server.app
```

The API will be available at:

```text
http://127.0.0.1:5000
```

## Seed sample data

Populate the database with sample records:

```bash
python -m server.seed
```

## Main endpoints

- GET /workouts
- POST /workouts
- GET /workouts/<id>
- DELETE /workouts/<id>
- GET /exercises
- POST /exercises
- POST /workouts/<workout_id>/exercises/<exercise_id>/workout_exercise
