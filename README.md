# Sports API

## Project Description

Sports API is an application that allows users to register, log in, and manage their favourite sports. Each user can create, view, update, and delete their own sports records.

The application uses session-based authentication to protect resources and ensure users can only manage their own sports.

## Features

- User registration and login.
- Password hashing using Bcrypt.
- Session-based authentication.
- Create, read, update, and delete sports.
- User-specific sports management.
- Pagination when retrieving sports.
- Data validation using Marshmallow.
- Database management using Flask-SQLAlchemy and Flask-Migrate.
- Database seeding with sample users and sports.

## Technologies Used

- Python
- Flask
- Flask-RESTful
- Flask-SQLAlchemy
- Flask-Migrate
- Flask-Bcrypt
- Marshmallow
- SQLite

## Installation and Setup

1. Clone the repository.

2. Navigate into the project directory.

3. Create a virtual environment:

   ```bash
   python3 -m venv venv
   ```

4. Activate the virtual environment:

   ```bash
   source venv/bin/activate
   ```

5. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```
   

## Database Setup

Database migrations are managed using Flask-Migrate. This allows changes to the database structure to be applied without manually recreating the database.

## Running the Application

The application runs using Flask's development server on port 5001.

Start the server with:

```bash
flask --app app run --port 5001
```

Access the API at `http://127.0.0.1:5001`.

## Seeding the Database

To populate the database with sample users and sports, run:

```bash
python3 seed.py
```


## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/register` | Register a new user |
| POST | `/login` | Log in a user |
| DELETE | `/logout` | Log out a user |
| GET | `/check-login` | Check authentication status |
| GET | `/sports` | Retrieve the logged-in user's sports |
| POST | `/sports` | Add a new sport |
| PATCH | `/sports/<id>` | Update a sport |
| DELETE | `/sports/<id>` | Delete a sport |

## Authentication


Users must register and log in before accessing protected sports endpoints. Passwords are hashed using Flask-Bcrypt before being stored in the database.

Each user can only access and manage their own sports records.

## Validation

Marshmallow schemas are used to validate incoming user and sports data.

Invalid or missing fields return validation errors.

## Author

Jimmy Mumo.