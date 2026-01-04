from flask import Flask, render_template, request, session
import random

app = Flask(__name__)
app.secret_key = "secret_key_123"

DIFFICULTY = {
    "easy": (50, 10),
    "medium": (100, 7),
    "hard": (200, 5)
}

@app.route("/", methods=["GET", "POST"])
def index():
    message = ""
    hint = ""

    # Start new game
    if request.method == "POST" and "difficulty" in request.form:
        level = request.form["difficulty"]
        max_num, attempts = DIFFICULTY[level]

        session["number"] = random.randint(1, max_num)
        session["attempts_left"] = attempts
        session["max_num"] = max_num
        session["game_over"] = False

        message = f"Game started! Guess a number between 1 and {max_num}"

    # Handle guess
    elif request.method == "POST" and "guess" in request.form:
        if not session.get("game_over", True):
            guess = int(request.form["guess"])
            number = session["number"]
            session["attempts_left"] -= 1

            if guess < number:
                hint = "📉 Try a higher number"
            elif guess > number:
                hint = "📈 Try a lower number"
            else:
                message = "🎉 Correct! You won!"
                session["game_over"] = True

            if session["attempts_left"] == 0 and not session["game_over"]:
                message = f"💀 Game Over! The number was {number}"
                session["game_over"] = True

    return render_template(
        "index.html",
        message=message,
        hint=hint,
        attempts=session.get("attempts_left"),
        max_num=session.get("max_num"),
        game_active="number" in session and not session.get("game_over", True)
    )

if __name__ == "__main__":
    app.run(debug=True)
