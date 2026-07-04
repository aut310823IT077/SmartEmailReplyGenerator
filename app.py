from flask import Flask, render_template, request
import google.generativeai as genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Configure Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Load Gemini model
model = genai.GenerativeModel("gemini-2.5-flash")


# ---------------- HOME PAGE ----------------
@app.route("/", methods=["GET", "POST"])
def home():

    reply = ""

    if request.method == "POST":

        email = request.form["email"]
        tone = request.form["tone"]

        prompt = f"""
You are an AI Email Assistant.

Generate a {tone} email reply.

Rules:
- Maximum 120 words.
- Be natural.
- Professional.
- Don't use placeholders.
- Don't add explanations.
- Return only the email reply.

Original Email:

{email}
"""

        try:
            response = model.generate_content(prompt)
            reply = response.text

        except Exception as e:
            reply = f"Error: {e}"

    return render_template("index.html", reply=reply)


# ---------------- ABOUT PAGE ----------------
@app.route("/about")
def about():
    return render_template("about.html")


# ---------------- CONTACT PAGE ----------------
@app.route("/contact")
def contact():
    return render_template("contact.html")


# ---------------- RUN APP ----------------
if __name__ == "__main__":
    app.run(debug=True)