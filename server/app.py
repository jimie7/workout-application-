from flask import Flask, make_response, request, jsonify
from flask_migrate import Migrate
from datetime import date
from schemas import ExerciseSchema, WorkoutSchema, WorkoutExerciseSchema
from marshmallow import ValidationError

from models import db, Workout, Exercise, WorkoutExercise

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

migrate = Migrate(app, db)

exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)

workout_schema = WorkoutSchema()
workouts_schema = WorkoutSchema(many=True)

workout_exercise_schema = WorkoutExerciseSchema()

@app.route('/workouts', methods=['GET'])
def get_workouts():
    workouts = Workout.query.all()

    return jsonify(workouts_schema.dump(workouts))

@app.route('/exercises', methods=['GET'])
def get_exercises():
    exercises = Exercise.query.all()

    return jsonify(exercises_schema.dump(exercises))

@app.route('/workouts/<int:id>', methods=['GET'])
def get_workout(id):
    workout = Workout.query.get(id)

    if workout:
        workout_data = workout_schema.dump(workout)

        workout_data["exercises"] = [
            workout_exercise_schema.dump(workout_exercise)
            for workout_exercise in workout.workout_exercises
        ]

        return jsonify(workout_data)

    return make_response(jsonify({"error": "Workout not found"}), 404)

@app.route('/exercises/<int:id>', methods=['GET'])
def get_exercise(id):
    exercise = Exercise.query.get(id)

    if exercise:
        exercise_data = exercise_schema.dump(exercise)

        exercise_data["workouts"] = [
            workout_exercise_schema.dump(workout_exercise)
            for workout_exercise in exercise.workout_exercises
        ]

        return jsonify(exercise_data)

    return make_response(jsonify({"error": "Exercise not found"}), 404)

@app.route('/workouts', methods=['POST'])
def create_workout():
    data = request.get_json()

    try:
        workout_data = workout_schema.load(data)

        new_workout = Workout(**workout_data)

        db.session.add(new_workout)
        db.session.commit()

        return make_response(jsonify(workout_schema.dump(new_workout)), 201)

    except ValidationError as err:
        return make_response(jsonify(err.messages), 400)

@app.route('/exercises', methods=['POST'])
def create_exercise():
    data = request.get_json()

    try:
        exercise_data = exercise_schema.load(data)

        new_exercise = Exercise(**exercise_data)

        db.session.add(new_exercise)
        db.session.commit()

        return make_response(jsonify(exercise_schema.dump(new_exercise)), 201)

    except ValidationError as err:
        return make_response(jsonify(err.messages), 400)

@app.route('/workouts/<int:id>', methods=['DELETE'])
def delete_workout(id):
    workout = Workout.query.get(id)

    if workout:
        WorkoutExercise.query.filter_by(workout_id=id).delete()

        db.session.delete(workout)
        db.session.commit()

        return make_response(jsonify({"message": "Workout deleted successfully"}), 200)

    return make_response(jsonify({"error": "Workout not found"}), 404)

@app.route('/exercises/<int:id>', methods=['DELETE'])
def delete_exercise(id):
    exercise = Exercise.query.get(id)

    if exercise:
        WorkoutExercise.query.filter_by(exercise_id=id).delete()

        db.session.delete(exercise)
        db.session.commit()

        return make_response(jsonify({"message": "Exercise deleted successfully"}), 200)

    return make_response(jsonify({"error": "Exercise not found"}), 404)

@app.route('/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercises', methods=['POST'])
def add_exercise_to_workout(workout_id, exercise_id):
    workout = Workout.query.get(workout_id)
    exercise = Exercise.query.get(exercise_id)

    if not workout or not exercise:
        return make_response(jsonify({"error": "Workout or exercise not found"}), 404)

    data = request.get_json()

    try:
        workout_exercise_data = workout_exercise_schema.load(data)

        workout_exercise = WorkoutExercise(
            workout_id=workout_id,
            exercise_id=exercise_id,
            **workout_exercise_data
        )

        db.session.add(workout_exercise)
        db.session.commit()

        return make_response(
            jsonify(workout_exercise_schema.dump(workout_exercise)), 201
        )

    except ValidationError as err:
        return make_response(jsonify(err.messages), 400)


if __name__ == '__main__':
    app.run(port=5555, debug=True)