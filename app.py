from flask import Flask, render_template, request, session
from hf_client import generate_response
from sheets import connect_sheet, save_message
import uuid

app = Flask(__name__)
app.secret_key = "super-secret-key"

sheet = connect_sheet()

@app.route("/", methods=["GET", "POST"])
def chat():
    if "session_id" not in session:
        session["session_id"] = str(uuid.uuid4())

    if "chat" not in session:
        session["chat"] = []

    if request.method == "POST":
        user_input = request.form["message"]

        session["chat"].append(("user", user_input))
        save_message(sheet, session["session_id"], "user", user_input)

        # Build messages in OpenAI format
        messages = []
        for role, msg in session["chat"]:
            messages.append({"role": role, "content": msg})

        print(f"Requesting LLM with session: {session['session_id']}")
        bot_reply = generate_response(messages)

        session["chat"].append(("assistant", bot_reply))
        save_message(sheet, session["session_id"], "assistant", bot_reply)

    return render_template("chat.html", chat=session["chat"])

if __name__ == "__main__":
    app.run(debug=True)
