from flask import Flask, request, jsonify, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "supersecretkey"
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# User model
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(20), nullable=False)  # "admin" or "user"

# Create tables if not exist
with app.app_context():
    db.create_all()

@app.route("/")
def home():
    return {"message": "✅ Flask is running! Try /signup or /login"}

@app.route("/signup", methods=["POST"])
def signup():
    try:
        data = request.json
        if not data or not data.get("username") or not data.get("password") or not data.get("role"):
            return jsonify({"message": "Missing required fields"}), 400

        # Check if user already exists
        existing_user = User.query.filter_by(username=data["username"]).first()
        if existing_user:
            return jsonify({"message": "Username already exists"}), 400

        hashed_pw = generate_password_hash(data["password"])
        new_user = User(username=data["username"], password=hashed_pw, role=data["role"])
        db.session.add(new_user)
        db.session.commit()
        return jsonify({"message": "User created successfully!"}), 200
    except Exception as e:
        return jsonify({"message": f"Error: {str(e)}"}), 500

@app.route("/login", methods=["POST"])
def login():
    try:
        data = request.json
        if not data or not data.get("username") or not data.get("password"):
            return jsonify({"message": "Missing username or password"}), 400

        user = User.query.filter_by(username=data["username"]).first()
        if user and check_password_hash(user.password, data["password"]):
            session["user"] = user.username
            session["role"] = user.role
            return jsonify({"message": "Login successful", "role": user.role}), 200
        return jsonify({"message": "Invalid credentials"}), 401
    except Exception as e:
        return jsonify({"message": f"Error: {str(e)}"}), 500
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///./users.db'

if __name__ == "__main__":
    app.run(debug=True)