from flask import Flask, jsonify
from flask_migrate import Migrate
from db_connection import db

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///workout_application_database.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db.init_app(app)
migrate = Migrate(app, db)

@app.route("/")
def home():
    return jsonify("Welcome to wourkpot app")

if __name__ == '__main__':
    app.run(debug=True)