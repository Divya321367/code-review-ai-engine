from flask import Flask, request, jsonify
import openai
from dotenv import load_dotenv
import os

load_dotenv()  # Load environment variables from .env

openai.api_key = os.getenv("OPENAI_API_KEY")

app = Flask(__name__)

@app.route('/suggest', methods=['POST'])
def suggest():
    data = request.get_json()
    code_snippet = data.get("code")

    if not code_snippet:
        return jsonify({"error": "No code provided"}), 400

    try:
        response = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful code review assistant."},
                {"role": "user", "content": f"Review this code:\n{code_snippet}"}
            ]
        )
        suggestions = response.choices[0].message.content
        return jsonify({"suggestions": suggestions})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
