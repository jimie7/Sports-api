from flask import Flask, make_response, jsonify, request, session
from flask_migrate import Migrate
from flask_restful import Api, Resource
from flask_bcrypt import Bcrypt

from models import db, User, Sport

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///sports.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SECRET_KEY"] = "some-super-secret-key"

db.init_app(app)

migrate = Migrate(app, db)

api = Api(app)

bcrypt = Bcrypt(app)


def check_login():
    if "user_id" not in session:
        return make_response(jsonify({"message": "Please log in first"}), 401)

class CheckLogin(Resource):
    def get(self):
        response = check_login()

        if response:
            return response

        return make_response(jsonify({"message": "You are logged in"}), 200)


api.add_resource(CheckLogin, "/check-login")

class Register(Resource):
    def post(self):
        data = request.get_json()

        username = data.get("username")
        email = data.get("email")
        password = data.get("password")

        if not username or not email or not password:
            return make_response(jsonify({"message": "All fields are required"}), 400)

        existing_user = User.query.filter_by(email=email).first()

        if existing_user:
            return make_response(jsonify({"message": "Email already exists"}), 400)

        hashed_password = bcrypt.generate_password_hash(password).decode("utf-8")

        new_user = User(
            username=username,
            email=email,
            password=hashed_password
        )

        db.session.add(new_user)
        db.session.commit()

        return make_response(jsonify({"message": "User registered successfully"}), 201)

class Login(Resource):
    def post(self):
        data = request.get_json()

        email = data.get("email")
        password = data.get("password")

        user = User.query.filter_by(email=email).first()

        if user and bcrypt.check_password_hash(user.password, password):
            session["user_id"] = user.id

            return make_response(jsonify({
                "message": "Login successful",
                "user_id": user.id,
                "username": user.username
            }), 200)

        return make_response(jsonify({"message": "Invalid email or password"}), 401)


class Logout(Resource):
    def delete(self):
        session.pop("user_id", None)

        return make_response(jsonify({"message": "Logout successful"}), 200)




api.add_resource(Register, "/register")
api.add_resource(Login, "/login")
api.add_resource(Logout, "/logout")
