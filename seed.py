from app import app
from models import db, User, Sport
from flask_bcrypt import Bcrypt

bcrypt = Bcrypt(app)

with app.app_context():
    db.drop_all()
    db.create_all()

    user1 = User(
        username="Mumo",
        email="mumo@gmail.com",
        password=bcrypt.generate_password_hash("football123").decode("utf-8")
    )

    user2 = User(
        username="Musembi",
        email="musembi@gmail.com",
        password=bcrypt.generate_password_hash("tennis456").decode("utf-8")
    )

    user3 = User(
        username="Chivayo",
        email="chivayo@gmail.com",
        password=bcrypt.generate_password_hash("basketball789").decode("utf-8")
    )

    db.session.add_all([user1, user2, user3])
    db.session.commit()

    sport1 = Sport(name="Football", category="Team Sport", user_id=user1.id)
    sport2 = Sport(name="Tennis", category="Individual Sport", user_id=user2.id)
    sport3 = Sport(name="Basketball", category="Team Sport", user_id=user3.id)

    db.session.add_all([sport1, sport2, sport3])
    db.session.commit()

    print("Database seeded successfully!")