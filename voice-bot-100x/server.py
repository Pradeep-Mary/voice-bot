from flask import Flask, request, jsonify, send_from_directory, render_template
import os, uuid
from dotenv import load_dotenv
from gtts import gTTS
import openai

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    raise Exception("OPENAI_API_KEY not set in environment.")
openai.api_key = OPENAI_API_KEY

app = Flask(__name__, static_folder='static', template_folder='templates')

# Simple endpoint to serve the web UI
@app.route("/")
def index():
    return render_template("index.html")

# Receive text from frontend, call OpenAI, return JSON with reply and audio file path
@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()
    if not data or "text" not in data:
        return jsonify({"error":"Missing 'text' in JSON body"}), 400
    user_text = data["text"]

    # System prompt: instruct the assistant to answer as the candidate
    system_prompt = (
        "You are answering interview questions on behalf of the candidate. "
        "Respond warmly, concisely, and in first person, reflecting a professional, honest, and human tone. "
        "If the question asks for personal background, keep it to 2-4 sentences. "
        "When appropriate, mention growth areas and examples of how I push boundaries."
    )

    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[
            {"role":"system", "content": system_prompt},
            {"role":"user", "content": user_text}
        ],
        max_tokens=400,
        temperature=0.7,
    )

    reply = response["choices"][0]["message"]["content"].strip()

    # Convert reply to speech (gTTS)
    filename = f"reply_{uuid.uuid4().hex}.mp3"
    path = os.path.join("static", filename)
    tts = gTTS(reply)
    tts.save(path)

    return jsonify({"reply": reply, "audio": f"/static/{filename}"})

# Health check
@app.route("/health")
def health():
    return "ok"

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
