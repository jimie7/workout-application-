# WORKOUT APPLICATION API

## Description

The Workout Application API is a Flask-based backend application designed to help users track their workouts and exercises.  
It helps users create workouts, manage exercises, associate exercises with workouts, and keep track of workout details.

## Technologies Used

- Python
- Flask
- Flask-SQLAlchemy
- Flask-Migrate
- Marshmallow
- SQLite
- Git and GitHub


## Database Models

The application contains three database models:

### 1. Exercise

Stores information about exercises.

- id
- name
- category
- equipment_needed

### 2. Workout

Stores information about individual workouts.

- id
- date
- duration_minutes
- notes

### 3. WorkoutExercise

Connects workouts and exercises through a many-to-many relationship.

- id
- workout_id
- exercise_id
- reps
- sets
- duration_seconds

## Relationships

- A workout can have many exercises.
- An exercise can belong to many workouts.
- WorkoutExercise connects workouts and exercises.
- WorkoutExercise stores additional information such as reps, sets, and duration.

## API Endpoints

### Workout Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/workouts` | Retrieve all workouts |
| GET | `/workouts/<id>` | Retrieve a specific workout |
| POST | `/workouts` | Create a new workout |
| DELETE | `/workouts/<id>` | Delete a workout |

### Exercise Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/exercises` | Retrieve all exercises |
| GET | `/exercises/<id>` | Retrieve a specific exercise |
| POST | `/exercises` | Create a new exercise |
| DELETE | `/exercises/<id>` | Delete an exercise |

### Workout Exercise Endpoint

| Method | Endpoint | Description |
|---|---|---|
| POST | `/workouts/<workout_id>/exercises/<exercise_id>/workout_exercises` | Add an exercise to a workout |

## Installation and Setup

### 1. Clone the Repository

```bash
git clone git@github.com:jimie7/workout-application-.git
```

### 2. Navigate into the Project

```bash
cd workout-application
```

### 3. Create a Virtual Environment

```bash
python3 -m venv venv
```

### 4. Activate the Virtual Environment

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Navigate to the Server Directory

```bash
cd server
```

### 7. Set Up the Database

```bash
flask db upgrade
```

### 8. Seed the Database

```bash
python seed.py
```

### 9. Run the Application

```bash
python app.py
```

The application runs at:

`http://127.0.0.1:5555`
## Future Improvements
- Implement user registration and login to allow users to manage their personal workout plans.
- Generate reports showing users' workout history and progress over time.


## Author

Jimmy Mumo