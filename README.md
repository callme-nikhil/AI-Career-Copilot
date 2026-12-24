# AI Career Copilot

A Flask web application prototype that analyzes a resume against a user's target job role. Users can paste resume text or upload a PDF/DOCX file, then receive an AI-generated overview of relevant skills, skill gaps, a learning roadmap, and interview questions.

## Features

- User registration, login, and logout.
- Resume input by pasting text or uploading a PDF/DOCX file.
- Target-role input to focus the analysis on a specific career goal.
- AI-generated relevant skills and missing skills.
- Suggested learning roadmap based on identified skill gaps.
- Role-focused interview questions.
- Saved analysis reports and report history for signed-in users.

## Tech Stack

- Python 3
- Flask and Flask-WTF
- SQLAlchemy
- OpenAI API (`gpt-4.1-mini` in the current code)
- SQLite by default; MySQL-compatible database configuration is also supported
- PyPDF for PDF text extraction
- python-docx for DOCX text extraction
- HTML and CSS

## Project Structure

```text
project3_ai_career_copilot/
├── app.py
├── ai.py
├── db.py
├── models.py
├── requirements.txt
├── .env.example
├── templates/
│   ├── base.html
│   ├── signup.html
│   ├── login.html
│   ├── dashboard.html
│   └── history.html
├── static/
│   └── style.css
└── README.md
```

## Requirements

- Python 3.8 or newer
- pip
- An OpenAI API key for resume analysis

## Installation and Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
   ```

2. Move into the project folder:

   ```bash
   cd YOUR_REPOSITORY/project3_ai_career_copilot
   ```

3. (Recommended) Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   ```

   Windows PowerShell:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

   macOS/Linux:

   ```bash
   source .venv/bin/activate
   ```

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Create a `.env` file by copying `.env.example` and set the required values:

   ```env
   FLASK_SECRET_KEY=replace_with_a_long_random_secret
   OPENAI_API_KEY=your_openai_api_key
   # Optional: defaults to local SQLite if omitted
   DATABASE_URL=sqlite:///career_copilot.db
   ```

   Generate a Flask secret key with:

   ```bash
   python -c "import secrets; print(secrets.token_hex(32))"
   ```

   Never commit your real `.env` file or API key. The repository should contain `.env.example`, not your private credentials.

## Run the Application

From the `project3_ai_career_copilot` directory, run:

```bash
python app.py
```

Then open:

```text
http://127.0.0.1:5000
```

Create an account, sign in, enter a target role, and provide resume text or upload a PDF/DOCX resume to request an analysis.

## Configuration Notes

- `FLASK_SECRET_KEY` is required for the Flask session and CSRF configuration.
- `OPENAI_API_KEY` is required for AI-powered analysis.
- `DATABASE_URL` is optional. If omitted, the application uses a local SQLite database named `career_copilot.db`.
- A MySQL-compatible URL can be supplied through `DATABASE_URL` when using a configured MySQL/TiDB database.

## Security, Privacy, and Limitations

- This is an educational prototype, not a production-ready hiring or career decision system.
- Passwords are stored as password hashes rather than plaintext.
- Flask-WTF CSRF protection is enabled.
- Uploaded files are limited by the application to 2 MB.
- Resume text is sent to the configured OpenAI API for analysis and is stored with the generated report in the application's database. Do not upload sensitive personal information unless you understand and accept this data handling.
- The application does not currently include rate limiting, password reset, or database migrations.
- AI-generated feedback can be inaccurate or incomplete. Review suggestions independently; do not treat the output as a hiring decision or a guarantee of employment.
- Use a fresh database when switching from an older schema, because automatic schema migrations are not implemented.

## Credits and Learning Reference

This project was built as a learning exercise following the tutorial:

**Sagar Chouksey — Coding With Sagar**  
**Tutorial:** *3 Python Projects to Add in Your Resume (Beginner to Advanced + AI)*  
https://www.youtube.com/watch?v=MBGhJFTULBo

Please retain this attribution when sharing or modifying the tutorial-based project. Add your own changes and improvements clearly if you extend the application.
