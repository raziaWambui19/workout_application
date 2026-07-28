from server.app import app
from server.models import db, Exercise, Workout

with app.app_context():
    db.drop_all()
    db.create_all()
    workout = Workout(date='2026-07-28', duration_minutes=30, notes='test')
    exercise = Exercise(name='Squat', category='Legs', equipment_needed=False)
    db.session.add_all([workout, exercise])
    db.session.commit()

with app.test_client() as client:
    checks = [
        ('GET /workouts', client.get('/workouts').status_code),
        ('POST /workouts', client.post('/workouts', json={'date': '2026-07-28', 'duration_minutes': 30, 'notes': 'test'}).status_code),
        ('GET /exercises', client.get('/exercises').status_code),
        ('POST /exercises', client.post('/exercises', json={'name': 'Bench Press', 'category': 'Upper Body', 'equipment_needed': True}).status_code),
        ('POST /workouts/<id>/exercises/<id>/workout_exercise', client.post(f'/workouts/{workout.id}/exercises/{exercise.id}/workout_exercise', json={'reps': 10, 'sets': 3, 'duration_seconds': 60}).status_code),
    ]
    for label, status in checks:
        print(f'{label}: {status}')
