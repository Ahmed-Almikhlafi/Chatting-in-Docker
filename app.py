from flask import Flask, render_template, request, redirect, url_for
import os

app = Flask(__name__)

DATA_DIR = "/massage-app/data"
os.makedirs(DATA_DIR, exist_ok=True)
LOG_FILE = os.path.join(DATA_DIR, "logs.txt")

if not os.path.exists(LOG_FILE):
    with open(LOG_FILE, "w") as f:
        f.write("Log file created\n")

messages = []

if os.path.exists(LOG_FILE):
    with open(LOG_FILE, "r") as f:
        for line in f:
            messages.append({"sender": "user", "text": line.strip()})

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        user_message = request.form.get("message")
        if user_message:
            messages.append({"sender": "user", "text": user_message})
            with open(LOG_FILE, "a") as f:
                f.write(user_message + "\n")
        return redirect(url_for("index"))
    return render_template("index.html", messages=messages)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
