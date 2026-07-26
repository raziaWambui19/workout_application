from flask import Blueprint, request, jsonify
from models import db, Workout, WorkoutExercise 
from schemas import (
    workout_schema,
    workouts_schema,
    
)

api = Blueprint("api", _name_)

# Get all workouts
@api.route("/workouts", methods=["GET"])
def get_workouts():
    workouts = Workout.query.all()
    return workouts_schema.jsonify(workouts), 200
# Get one workout
@api.route("/workouts/<int:id>", methods=["GET"])
def get_workout(id):
    workout = Workout.query.get_or_404(id)
    return workout_schema.jsonify(workout), 200
# Create workout
@api.route("/workouts", methods=["POST"])
def create_workout():
    data = request.get_json()

    errors = workout_schema.validate(data)
    if errors:
        return jsonify(errors), 400

    workout = Workout(
        date=data["date"],
        duration_minutes=data["duration_minutes"],
        notes=data.get("notes")
    )

    db.session.add(workout)
    db.session.commit()

    return workout_schema.jsonify(workout), 201
# Delete workout
@api.route("/workouts/<int:id>", methods=["DELETE"])
def delete_workout(id):
    workout = Workout.query.get_or_404(id)

    db.session.delete(workout)
    db.session.commit()

    return jsonify({"message": "Workout deleted successfully"}), 200