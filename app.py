from flask import Flask, render_template, request
import random

app = Flask(__name__)

number = random.randint(1, 100)
attempts = 0

@app.route("/", methods=["GET", "POST"])
def index():
    global number, attempts
    message = ""

    if request.method == "POST":
        try:
            guess = int(request.form["guess"])
            attempts += 1

            if guess < 1 or guess > 100:
                message = "Please enter a number between 1 and 100."
            elif guess > number:
                message = "Too high! 📈"
            elif guess < number:
                message = "Too low! 📉"
            else:
                message = f"🎉 Correct! You guessed it in {attempts} attempts."
        except:
            message = "Invalid input!"

    return render_template("index.html", message=message, attempts=attempts)

if __name__ == "__main__":
    app.run(debug=True)