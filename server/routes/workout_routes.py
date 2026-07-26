from flask import Blueprint, request, jsonify
from models import db, Exercise
from schemas import (
    exercise_schema,
    exercises_schema,
)

api = Blueprint("api", _name_)
#Exercise Routes
# Get all exercises
@api.route("/exercises", methods=["GET"])
def get_exercises():
    exercises = Exercise.query.all()
    return exercises_schema.jsonify(exercises), 200
# Get one exercise
@api.route("/exercises/<int:id>", methods=["GET"])
def get_exercise(id):
    exercise = Exercise.query.get_or_404(id)
    return exercise_schema.jsonify(exercise), 200
# Create exercise
@api.route("/exercises", methods=["POST"])
def create_exercise():
    data = request.get_json()

    errors = exercise_schema.validate(data)
    if errors:
        return jsonify(errors), 400

    exercise = Exercise(
        name=data["name"],
        category=data["category"],
        equipment_needed=data["equipment_needed"]
    )

    db.session.add(exercise)
    db.session.commit()

    return exercise_schema.jsonify(exercise), 201
# Delete exercise
@api.route("/exercises/<int:id>", methods=["DELETE"])
def delete_exercise(id):
    exercise = Exercise.query.get_or_404(id)

    db.session.delete(exercise)
    db.session.commit()

    return jsonify({"message": "Exercise deleted successfully"}), 200