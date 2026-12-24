import json
import logging
import os

import docx
from flask import Flask, redirect, render_template, request, session
from flask_wtf.csrf import CSRFProtect
from pypdf import PdfReader
from sqlalchemy.exc import IntegrityError
from werkzeug.security import check_password_hash, generate_password_hash

from db import Base, SessionLocal, engine  # db.py .env load karta hai
import models
from ai import analyze_resume

MAX_RESUME_CHARS = 15000

secret_key = os.getenv("FLASK_SECRET_KEY")
if not secret_key:
    raise RuntimeError("FLASK_SECRET_KEY set karein (README dekhein).")

app = Flask(__name__)
app.config.update(
    SECRET_KEY=secret_key,
    MAX_CONTENT_LENGTH=2 * 1024 * 1024,
    SESSION_COOKIE_SAMESITE="Lax",
)
CSRFProtect(app)
Base.metadata.create_all(bind=engine)


@app.route("/")
def home():
    return redirect("/dashboard" if "user" in session else "/login")


@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "GET":
        return render_template("signup.html")

    email = request.form.get("email", "").strip().lower()
    password = request.form.get("password", "")
    if "@" not in email or len(email) > 100 or len(password) < 8:
        return render_template("signup.html", error="Valid email aur 8+ character password dein."), 400

    with SessionLocal() as db:
        db.add(models.User(email=email, password_hash=generate_password_hash(password)))
        try:
            db.commit()
        except IntegrityError:
            return render_template("signup.html", error="Account already exists."), 409
    return redirect("/login")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("login.html")

    email = request.form.get("email", "").strip().lower()
    password = request.form.get("password", "")
    with SessionLocal() as db:
        user = db.query(models.User).filter_by(email=email).first()
        if user and check_password_hash(user.password_hash, password):
            session.clear()
            session["user"] = user.email
            return redirect("/dashboard")
    return render_template("login.html", error="Invalid email ya password."), 401


def read_upload(file):
    """PDF/DOCX se text nikalta hai."""
    name = file.filename.lower()
    if name.endswith(".pdf"):
        return "".join(page.extract_text() or "" for page in PdfReader(file).pages)
    if name.endswith(".docx"):
        return "\n".join(p.text for p in docx.Document(file).paragraphs)
    raise ValueError("Unsupported file type")


@app.route("/dashboard", methods=["GET", "POST"])
def dashboard():
    if "user" not in session:
        return redirect("/login")

    result = None
    if request.method == "POST":
        goal = request.form.get("role", "").strip()[:100]
        resume = request.form.get("resume", "").strip()
        file = request.files.get("file")

        if file and file.filename:
            try:
                resume = read_upload(file).strip()
            except Exception:
                logging.exception("Upload read failed")
                result = {"error": "File read nahi hui. Valid PDF ya DOCX upload karein."}

        if not result and not (resume and goal):
            result = {"error": "Resume (readable text) aur target role dono chahiye."}

        if not result:
            resume = resume[:MAX_RESUME_CHARS]
            result = analyze_resume(resume, goal)
            if "error" not in result:
                with SessionLocal() as db:
                    user = db.query(models.User).filter_by(email=session["user"]).first()
                    if user:
                        db.add(models.Report(user_id=user.id, resume_text=resume,
                                             result=json.dumps(result)))
                        db.commit()

    return render_template("dashboard.html", user=session["user"], result=result)


@app.route("/history")
def history():
    if "user" not in session:
        return redirect("/login")

    reports = []
    with SessionLocal() as db:
        user = db.query(models.User).filter_by(email=session["user"]).first()
        rows = db.query(models.Report).filter_by(user_id=user.id).all() if user else []
        for row in rows:
            try:
                parsed = json.loads(row.result)
            except (TypeError, ValueError):
                parsed = {}
            reports.append({"resume": row.resume_text, "result": parsed})
    return render_template("history.html", reports=reports)


@app.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return redirect("/login")


if __name__ == "__main__":
    app.run(debug=os.getenv("FLASK_DEBUG") == "1")
