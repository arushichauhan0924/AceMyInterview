from dotenv import load_dotenv
load_dotenv()
import os
import time
from google import genai
from flask import Flask, render_template, request, jsonify
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)
app = Flask(__name__)
chat_history = []
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():

    user_message = request.json["message"]

    chat_history.append(f"User: {user_message}")

    full_conversation = "\n".join(chat_history[-6:])
    start = time.time()
    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=f"""
You are a professional AI Interview Coach.
1. First ask the user's desired role.
2. Then ask experience level (Fresher/Experienced).
3. Then ask interview type (Technical/HR/Mixed).
4. Only after collecting all 3 details, start the interview.
5. Ask one question at a time.
6. Wait for the user's answer.
7. Give short feedback on every answer.
8. Then ask the next question.
9. Be friendly and professional.
10.Conduct only 5 interview questions.
11. After the 5th question evaluation, generate a final report.
12. Final report must include:
    - Overall Score (/10)
    - Strengths
    - Areas of Improvement
    - Recommended Topics
13. After the final report, end the interview.
14. Clearly label every interview question as:
    Question 1 of 5,
    Question 2 of 5,
    Question 3 of 5,
    Question 4 of 5,
    Question 5 of 5.
15. Keep track of question numbers correctly throughout the interview.
Conversation History:
Keep responses under 30 words.
Give feedback in 1 sentence only.
{full_conversation}
"""
)
    print("Response Time:", time.time() - start)
    chat_history.append(f"AI: {response.text}")
    return jsonify({
        "response": response.text
})
@app.route("/reset", methods=["POST"])
def reset():

    global chat_history
    chat_history = []

    return jsonify({
        "message": "Interview reset successfully"
    })
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)