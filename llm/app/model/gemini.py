from flask import Flask, request, jsonify
from flask_cors import CORS
import google.generativeai as genai

app = Flask(__name__)
genai.configure(api_key="")
CORS(app, resources={r"/chat/*": {"origins": "*"}}, supports_credentials=True)

def jawab_chat(history):
    try:
        model = genai.GenerativeModel("gemini-2.5-flash")
        response = model.generate_content(history)

        return response.text
    except Exception as e:
        print("error calling gemini API:", e)
        return "maaf, terjadi kesalahan saat memproses permintaan."

@app.route("/chat/gemini", methods=["POST"])
def chat():
    data = request.json
    history = data.get("history", [])
    if not history:
        return jsonify({"error": "history required"}), 400

    reply = jawab_chat(history)
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(port=5000, debug=True)