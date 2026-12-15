from flask import Flask, make_response, jsonify, request, session
from flask_migrate import Migrate
from flask_restful import Api, Resource
from flask_bcrypt import Bcrypt
from schemas import UserSchema, SportSchema
from marshmallow import ValidationError

from models import db, User, Sport

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///sports.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SECRET_KEY"] = "some-super-secret-key"

db.init_app(app)

migrate = Migrate(app, db)

api = Api(app)

bcrypt = Bcrypt(app)

user_schema = UserSchema()
sport_schema = SportSchema()
sports_schema = SportSchema(many=True)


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

class Sports(Resource):
    def get(self):
        response = check_login()

        if response:
            return response

        user_id = session["user_id"]

        sports = Sport.query.filter_by(user_id=user_id).paginate(
           page=1,
           per_page=2
        )

        sports_list = sports_schema.dump(sports.items)

        return make_response(jsonify(sports_list), 200)

    def post(self):
        response = check_login()

        if response:
            return response

        data = request.get_json()
        

        try:
            sport_data = sport_schema.load(data)
        except ValidationError as error:
            return make_response(jsonify(error.messages), 400)

        new_sport = Sport(
            name=sport_data["name"],
            category=sport_data["category"],
            user_id=session["user_id"]
        )

        db.session.add(new_sport)
        db.session.commit()

        return make_response(jsonify({
           "message": "Sport added successfully"
        }), 201)


    def patch(self, id):
        response = check_login()

        if response:
            return response

        sport = Sport.query.filter_by(
            id=id,
            user_id=session["user_id"]
        ).first()

        if not sport:
            return make_response(jsonify({"message": "Sport not found"}), 404)

        data = request.get_json()

        try:
            sport_data = sport_schema.load(data, partial=True)
        except ValidationError as error:
            return make_response(jsonify(error.messages), 400)

        if "name" in sport_data:
            sport.name = sport_data["name"]

        if "category" in sport_data:
            sport.category = sport_data["category"]

        db.session.commit()

        return make_response(jsonify({
            "message": "Sport updated successfully"
        }), 200)

    def delete(self, id):
        response = check_login()

        if response:
            return response

        sport = Sport.query.filter_by(
            id=id,
            user_id=session["user_id"]
        ).first()

        if not sport:
            return make_response(jsonify({"message": "Sport not found"}), 404)

        db.session.delete(sport)
        db.session.commit()

        return make_response(jsonify({
            "message": "Sport deleted successfully"
        }), 200)

class Register(Resource):
    def post(self):
        data = request.get_json()

        try:
            user_data = user_schema.load(data)
        except ValidationError as error:
            return make_response(jsonify(error.messages), 400)

        username = user_data["username"]
        email = user_data["email"]
        password = user_data["password"]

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
api.add_resource(Sports, "/sports", "/sports/<int:id>")