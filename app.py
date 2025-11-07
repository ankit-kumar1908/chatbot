from flask import Flask, render_template, request, jsonify, session
from chatbot.sentiment import analyze_sentiment
# from chatbot.ai_engine import generate_ai_response
from chatbot.database import init_db, log_conversation, log_mood
from chatbot.journaling import save_journal, prompt_journal_reflection
import uuid
import os
from google import genai

# --------------------------------
# Flask App Setup
# --------------------------------
app = Flask(__name__)
app.secret_key = "mindmend_secret"

# Initialize database
init_db()

# Assign a session ID for each visitor
@app.before_request
def ensure_session():
    if "session_id" not in session:
        session["session_id"] = str(uuid.uuid4())

# --------------------------------
# Configure AI APIs
# --------------------------------
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
# openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# --------------------------------
# Page Routes
# --------------------------------
@app.route('/')
def home():
    return render_template('index.html', title='Home')

@app.route('/about')
def about():
    return render_template('about.html', title='About')

@app.route('/chat')
def chat_page():
    return render_template('chat.html', title='Chat')

# --------------------------------
# Main Chat API Logic (Gemini + OpenAI fallback)
# --------------------------------
# @app.route("/chat_api", methods=["POST"])
# def chat_api():
#     data = request.get_json()
#     user_message = data.get("message", "").strip()

#     if not user_message:
#         return jsonify({"reply": "Please tell me how you're feeling today 💬"})

#     session_id = session.get("session_id")

#     # Analyze sentiment
#     sentiment = analyze_sentiment(user_message)

#     # Try Gemini first
#     # try:
#         model = genai.GenerativeModel("models/gemini-1.5-pro")
#         response = model.generate_content(user_message)
#         if response and hasattr(response, "text") and response.text.strip():
#             reply = response.text.strip()
#         else:
#             raise ValueError("Empty response from Gemini")

    # except Exception as gemini_error:
    #     print(f"[Gemini ERROR] {gemini_error}")
    #     print("⚠️ Falling back to OpenAI...")

    #     try:
    #         completion = openai_client.chat.completions.create(
    #             model="gpt-4o-mini",
    #             messages=[
    #                 {"role": "system", "content": "You are MindMend, a kind and empathetic AI mental health companion. Always respond warmly, provide emotional support, and encourage self-reflection."},
    #                 {"role": "user", "content": user_message}
    #             ]
    #         )
    #         reply = completion.choices[0].message.content.strip()
    #     except Exception as openai_error:
    #         print(f"[OpenAI ERROR] {openai_error}")
    #         reply = "I'm having some trouble connecting right now, but I'm here for you 💙"

    # Log to database
    # log_conversation(session_id, user_message, reply)
    # log_mood(session_id, sentiment)

    # # Journal prompt suggestion
    # if "reflect" in user_message.lower() or "journal" in user_message.lower():
    #     reflection_prompt = prompt_journal_reflection(user_message)
    #     save_journal(session_id, user_message)
    #     reply += f"\n\n🪶 {reflection_prompt}"

    # return jsonify({
    #     "reply": reply,
    #     "sentiment": sentiment
    # })

# --------------------------------
# Mood Check-In API
# --------------------------------
@app.route('/mood_checkin', methods=['GET'])
def mood_checkin():
    return jsonify({
        "prompt": "How are you feeling today? (Type 'mood: [your mood]' to record it)"
    })


@app.route('/test',methods=['POST'])
def testRes():
    client = genai.Client()

    response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Explain how AI works in a few words",
    )
    return jsonify({
        "prompt": response
    })

# --------------------------------
# Run the App
# --------------------------------
if __name__ == '__main__':
    app.run(debug=True)
