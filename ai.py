import json
import logging
from openai import OpenAI

def analyze_resume(resume_text, user_goal):
    prompt = f"""
You are a senior software engineer and hiring manager.
Evaluate the resume based on the user's goal: "{user_goal}".

Strict rules:
- Extract only relevant skills for this goal.
- Remove irrelevant tools (like Excel for Backend Engineer, etc.).
- Identify real skill gaps.
- Generate roadmap only for missing skills.
- Make output different based on the target goal.
- Return ONLY valid JSON in the exact format below:

{{
  "skills": ["skill1", "skill2"],
  "missing_skills": ["missing1", "missing2"],
  "roadmap": ["step1", "step2"],
  "interview_questions": ["question1", "question2"]
}}

Resume:
{resume_text}
"""

    try:
        client = OpenAI()  # OPENAI_API_KEY environment se aati hai
        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            temperature=0.3,
            messages=[
                {"role": "system", "content": "You are a strict hiring manager."},
                {"role": "user", "content": prompt}
            ]
        )

        content = response.choices[0].message.content.strip()
        start = content.find("{")
        end = content.rfind("}") + 1
        return json.loads(content[start:end])

    except Exception:
        logging.exception("Resume analysis failed")
        return {
            "skills": [],
            "missing_skills": [],
            "roadmap": [],
            "interview_questions": [],
            "error": "Analysis fail ho gaya. API key check karke dobara try karein."
        }
