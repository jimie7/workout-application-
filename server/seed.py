from app import app
from models import db, Exercise, Workout, WorkoutExercise
from datetime import date

with app.app_context():
    Exercise.query.delete()
    Workout.query.delete()
    WorkoutExercise.query.delete()

    exercise1 = Exercise(
        name="Push-ups",
        category="Strength",
        equipment_needed=False
    )

    exercise2 = Exercise(
        name="Running",
        category="Cardio",
        equipment_needed=False
    )

    exercise3 = Exercise(
        name="Bench Press",
        category="Strength",
        equipment_needed=True
    )

    workout1 = Workout(
        date=date(2026, 12, 1),
        duration_minutes=45,
        notes="Morning strength training"
    )

    workout2 = Workout(
        date=date(2026, 12, 2),
        duration_minutes=30,
        notes="Cardio workout"
    )

    workout_exercise1 = WorkoutExercise(
        workout=workout1,
        exercise=exercise1,
        reps=15,
        sets=3,
        duration_seconds=None
    )

    workout_exercise2 = WorkoutExercise(
        workout=workout1,
        exercise=exercise3,
        reps=10,
        sets=3,
        duration_seconds=None
    )

    workout_exercise3 = WorkoutExercise(
        workout=workout2,
        exercise=exercise2,
        reps=None,
        sets=None,
        duration_seconds=1800
    )

    db.session.add_all([
        workout_exercise1,
        workout_exercise2,
        workout_exercise3
    ])

    db.session.commit()

    db.session.add_all([workout1, workout2])
    db.session.commit()

    db.session.add_all([exercise1, exercise2, exercise3])
    db.session.commit()