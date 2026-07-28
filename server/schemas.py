from flask_marshmallow import Marshmallow
from marshmallow import validates, ValidationError
from marshmallow.validate import Length, Range

ma = Marshmallow()


# ==========================
# Exercise Schema
# ==========================
class ExerciseSchema(ma.Schema):
    class Meta:
        fields = (
            "id",
            "name",
            "category",
            "equipment_needed"
        )
    id = ma.Integer(dump_only=True)
    name = ma.String(
        required=True,
        validate=Length(min=2, max=100)
    )

    category = ma.String(
        required=True,
        validate=Length(min=2, max=50)
    )

    equipment_needed = ma.Boolean(required=True)

    @validates("name")
    def validate_name(self, value, **kwargs):
        if value.strip() == "":
            raise ValidationError("Exercise name cannot be empty.")


# ==========================
# Workout Schema
# ==========================
class WorkoutSchema(ma.Schema):
    class Meta:
        fields = (
            "id",
            "date",
            "duration_minutes",
            "notes"
        )
    id = ma.Integer(dump_only=True)
    date = ma.Date(required=True)
    duration_minutes = ma.Integer(
        required=True,
        validate=Range(min=1)
    )

    notes = ma.String(
        validate=Length(max=500)
    )


# ==========================
# WorkoutExercise Schema
# ==========================
class WorkoutExerciseSchema(ma.Schema):
    class Meta:
        fields = (
            "id",
            "workout_id",
            "exercise_id",
            "reps",
            "sets",
            "duration_seconds"
        )
    id = ma.Integer(dump_only=True)
    workout_id = ma.Integer(required=True)

    exercise_id = ma.Integer(required=True)

    reps = ma.Integer(
        required=True,
        validate=Range(min=1)
    )

    sets = ma.Integer(
        required=True,
        validate=Range(min=1)
    )

    duration_seconds = ma.Integer(
        required=True,
        validate=Range(min=0)
    )


# ==========================
# Schema Objects
# ==========================
exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)

workout_schema = WorkoutSchema()
workouts_schema = WorkoutSchema(many=True)

workout_exercise_schema = WorkoutExerciseSchema()
workout_exercises_schema = WorkoutExerciseSchema(many=True)