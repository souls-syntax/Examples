import logging
from flask import Flask, redirect, render_template, request, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash

# --- Logging ---
log = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)

# --- App setup ---
app = Flask(__name__, template_folder="templates")

# config dict SQLAlchemy reads this to know what db to connect to
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///./database.sqlite3"
app.config["SECRET_KEY"] = "your-secret-key"  # required for sessions/flash
app.config["UPLOAD_FOLDER"] = "uploads/"  # wherever you're storing files

db = SQLAlchemy(app)


# --- Models ---
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    role = db.Column(db.String(20), default="user")  # "user" | "admin"


# --- Seed admin ---
ADMIN_EMAIL = "admin@example.com"
ADMIN_PASSWORD = "admin_secret_key"  # change this, obviously

with app.app_context():
    db.create_all()  # creates tables if they don't exist yet

    existing = User.query.filter_by(email=ADMIN_EMAIL).first()
    if existing is None:
        admin = User(
            email=ADMIN_EMAIL,
            password_hash=generate_password_hash(ADMIN_PASSWORD),
            role="admin",
        )
        db.session.add(admin)
        db.session.commit()
        log.info("Admin created")
    else:
        log.info("Admin already exists")


# --- Routes ---
@app.route("/")
def index():
    return render_template("index.html")


# --- Entry point ---
if __name__ == "__main__":
    app.run(debug=True)  # debug=True is dev only
