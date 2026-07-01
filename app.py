from flask import Flask, render_template, request
import google.generativeai as genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Create Flask app
app = Flask(__name__)

# Configure Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Load Gemini model
model = genai.GenerativeModel("gemini-2.5-flash")


# -----------------------------
# Home Page
# -----------------------------
@app.route("/", methods=["GET", "POST"])
def home():

    reply = ""

    if request.method == "POST":

        email = request.form.get("email")
        tone = request.form.get("tone")

        prompt = f"""
You are an AI Email Assistant.

Generate a {tone} email reply.

Rules:
- Maximum 120 words.
- Be natural.
- Professional.
- Do NOT use placeholders like [Your Name].
- Return only the email body.

Original Email:

{email}
"""

        try:
            response = model.generate_content(prompt)
            reply = response.text

        except Exception as e:
            reply = f"Error: {str(e)}"

    return render_template("index.html", reply=reply)


# -----------------------------
# About Page
# -----------------------------
@app.route("/about")
def about():
    return render_template("about.html")


# -----------------------------
# Contact Page
# -----------------------------
@app.route("/contact")
def contact():
    return render_template("contact.html")


# -----------------------------
# Run Flask
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)