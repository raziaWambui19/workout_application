import unittest

from sqlalchemy import inspect

from server.app import app
from server.models import db, Exercise, Workout


class AppDatabaseInitializationTest(unittest.TestCase):
    def test_required_tables_are_created_on_app_startup(self):
        with app.app_context():
            tables = set(inspect(db.engine).get_table_names())

        self.assertIn("workouts", tables)
        self.assertIn("exercises", tables)
        self.assertIn("workout_exercises", tables)

    def test_creating_workout_accepts_iso_date_string(self):
        with app.app_context():
            db.drop_all()
            db.create_all()

        with app.test_client() as client:
            response = client.post(
                "/workouts",
                json={"date": "2026-07-28", "duration_minutes": 30, "notes": "test"},
            )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.get_json()["duration_minutes"], 30)
        self.assertEqual(response.get_json()["date"], "2026-07-28")

    def test_exercise_routes_work(self):
        with app.app_context():
            db.drop_all()
            db.create_all()

        with app.test_client() as client:
            create_response = client.post(
                "/exercises",
                json={
                    "name": "Bench Press",
                    "category": "Upper Body",
                    "equipment_needed": True,
                },
            )
            list_response = client.get("/exercises")

        self.assertEqual(create_response.status_code, 201)
        self.assertEqual(list_response.status_code, 200)
        self.assertEqual(list_response.get_json()[0]["name"], "Bench Press")

    def test_workout_exercise_route_work(self):
        with app.app_context():
            db.drop_all()
            db.create_all()
            workout = Workout(date="2026-07-28", duration_minutes=30, notes="test")
            exercise = Exercise(name="Squat", category="Legs", equipment_needed=False)
            db.session.add_all([workout, exercise])
            db.session.commit()

        with app.test_client() as client:
            response = client.post(
                f"/workouts/{workout.id}/exercises/{exercise.id}/workout_exercise",
                json={"reps": 10, "sets": 3, "duration_seconds": 60},
            )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.get_json()["reps"], 10)


if __name__ == "__main__":
    unittest.main()
