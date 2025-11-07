# import os
# import random
# # from openai import OpenAI
# import google.generativeai as genai
# from dotenv import load_dotenv

# load_dotenv()

# # Load API keys
# OPENAI_KEY = os.getenv("OPENAI_API_KEY")
# GEMINI_KEY = os.getenv("GEMINI_API_KEY")

# # Configure clients
# # openai_client = OpenAI(api_key=OPENAI_KEY)
# genai.configure(api_key=GEMINI_KEY)

# def generate_ai_response(user_input, sentiment):
#     """
#     Alternate between OpenAI GPT-4o-mini and Gemini for dynamic replies.
#     """
#     prompt = f"""
#     You are MindMend — an empathetic AI mental health support chatbot.
#     The user's emotional tone is {sentiment}.
#     Provide a compassionate, safe, and supportive response.
#     Avoid giving medical advice or diagnoses.
#     Suggest simple coping techniques or helpful resources when relevant.
#     User: {user_input}
#     MindMend:
#     """

#     try:
#         if random.random() > 0.5 and OPENAI_KEY:
#             # Use OpenAI GPT
#             response = openai_client.chat.completions.create(
#                 model="gpt-4o-mini",
#                 messages=[{"role": "user", "content": prompt}],
#                 temperature=0.8
#             )
#             return response.choices[0].message.content.strip()

#         elif GEMINI_KEY:
#             # Use Google Gemini
#             model = genai.GenerativeModel("gemini-1.5-flash")
#             result = model.generate_content(prompt)
#             return result.text.strip() if result.text else "I'm here to listen. Tell me more about that."

#         else:
#             return "AI services are unavailable at the moment. Please try again later."

#     except Exception as e:
#         print(f"[ERROR] AI response failed: {e}")
#         return "I'm having trouble thinking right now, but I'm here for you."
