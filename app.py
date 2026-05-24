from flask import Flask, request, jsonify
from flask_cors import CORS
from openai import OpenAI
import os

app = Flask(__name__)
CORS(app)  # 🔥 THIS LINE FIXES YOUR PROBLEM
client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

@app.route("/quiz", methods=["POST"])
def generate_quiz():
    content = request.json.get("content", "")

    prompt = f"""
    Generate 5 MCQs from this text.
    Each question must have 4 options and one correct answer.

    Return ONLY valid JSON:
    [
      {{
        "question": "...",
        "options": ["A", "B", "C", "D"],
        "answer": "A"
      }}
    ]

    Text:
    {content}
    """

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    try:
        data = json.loads(response.choices[0].message.content)
    except:
        return jsonify({"error": "Invalid AI response"}), 500

    return jsonify(data)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
