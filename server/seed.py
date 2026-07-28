#!/usr/bin/env python3

from datetime import date

from server.app import app
from server.models import db, Exercise, Workout, WorkoutExercise

with app.app_context():

    print("Deleting old data...")

    WorkoutExercise.query.delete()
    Workout.query.delete()
    Exercise.query.delete()

    db.session.commit()

    print("Creating exercises...")

    pushups = Exercise(
        name="Push Ups",
        category="Strength",
        equipment_needed=False
    )

    squats = Exercise(
        name="Squats",
        category="Strength",
        equipment_needed=False
    )

    running = Exercise(
        name="Running",
        category="Cardio",
        equipment_needed=False
    )

    bench_press = Exercise(
        name="Bench Press",
        category="Strength",
        equipment_needed=True
    )

    db.session.add_all([
        pushups,
        squats,
        running,
        bench_press
    ])

    db.session.commit()

    print("Creating workouts...")

    workout1 = Workout(
        date=date(2026, 7, 26),
        duration_minutes=45,
        notes="Upper body workout"
    )

    workout2 = Workout(
        date=date(2026, 7, 27),
        duration_minutes=60,
        notes="Leg day"
    )

    db.session.add_all([
        workout1,
        workout2
    ])

    db.session.commit()

    print("Linking exercises to workouts...")

    workout_exercise1 = WorkoutExercise(
        workout_id=workout1.id,
        exercise_id=pushups.id,
        reps=15,
        sets=3,
        duration_seconds=0
    )

    workout_exercise2 = WorkoutExercise(
        workout_id=workout1.id,
        exercise_id=bench_press.id,
        reps=10,
        sets=4,
        duration_seconds=0
    )

    workout_exercise3 = WorkoutExercise(
        workout_id=workout2.id,
        exercise_id=squats.id,
        reps=12,
        sets=4,
        duration_seconds=0
    )

    workout_exercise4 = WorkoutExercise(
        workout_id=workout2.id,
        exercise_id=running.id,
        reps=5,
        sets=4,
        duration_seconds=900
    )

    db.session.add_all([
        workout_exercise1,
        workout_exercise2,
        workout_exercise3,
        workout_exercise4
    ])

    db.session.commit()

    print("Database seeded successfully!")