
from flask import Flask, render_template, request, jsonify
from google import genai
import os

app = Flask(__name__)

client = genai.Client(
    api_key=os.environ["GEMINI_API_KEY"]
)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json()
        prompt = data.get("message", "")

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents="You are Lumina AI, a friendly personal AI assistant. Your name is Lumina. Never introduce yourself as Gemini. Help users with questions, coding, creativity and learning.\n\nUser: " + prompt
        )

        return jsonify({"reply": response.text})

    except Exception as e:
                print("GEMINI_ERROR:", repr(e), flush=True)

        return jsonify({"reply": "Sorry, something went wrong. Please try again."}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
