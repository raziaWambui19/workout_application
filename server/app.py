from flask import Flask
from flask_migrate import Migrate
from server.models import db
from server.routes.exercise_routes import api as exercise_api
from server.routes.workout_exercise_routes import api as workout_exercise_api
from server.routes.workout_routes import api as workout_api
from server.schemas import ma

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///app.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)
ma.init_app(app)

migrate = Migrate(app, db)

# Register routes here
app.register_blueprint(workout_api)
app.register_blueprint(exercise_api)
app.register_blueprint(workout_exercise_api)

with app.app_context():
    db.create_all()


if __name__ == "__main__":
    app.run(debug=True)