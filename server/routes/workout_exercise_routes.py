from flask import Blueprint, request, jsonify
from server.models import db, Workout, Exercise, WorkoutExercise
from server.schemas import (
    
    workout_exercise_schema,
)

api = Blueprint("workout_exercise_api", __name__)

#WorkoutExercise Route
# Add exercise to a workout
#POST /workouts/<workout_id>/exercises/<exercise_id>/workout_exercise
@api.route("/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercise", methods=["POST"])
def add_exercise_to_workout(workout_id, exercise_id):

    workout = Workout.query.get_or_404(workout_id)
    exercise = Exercise.query.get_or_404(exercise_id)

    data = request.get_json()

    errors = workout_exercise_schema.validate(data)
    if errors:
        return jsonify(errors), 400

    workout_exercise = WorkoutExercise(
        workout_id=workout.id,
        exercise_id=exercise.id,
        reps=data["reps"],
        sets=data["sets"],
        duration_seconds=data["duration_seconds"]
    )

    db.session.add(workout_exercise)
    db.session.commit()

    return workout_exercise_schema.dump(workout_exercise), 201