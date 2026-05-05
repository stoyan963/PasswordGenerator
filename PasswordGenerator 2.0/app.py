from flask import Flask, render_template, request
import random
import string

app = Flask(__name__)

def generate_password(length, use_upper, use_lower, use_numbers, use_special):
    chars = ""
    if use_upper:
        chars += string.ascii_uppercase
    if use_lower:
        chars += string.ascii_lowercase
    if use_numbers:
        chars += string.digits
    if use_special:
        chars += "!@#$%^&*()_+-=[]{}|;:,.<>?"
    if not chars:
        return "Избери поне един вид символи!"
    return "".join(random.choice(chars) for _ in range(length))

@app.route("/", methods=["GET", "POST"])
def index():
    password = ""
    if request.method == "POST":
        length      = int(request.form.get("length", 12))
        use_upper   = "upper" in request.form
        use_lower   = "lower" in request.form
        use_numbers = "numbers" in request.form
        use_special = "special" in request.form
        password = generate_password(length, use_upper, use_lower, use_numbers, use_special)
    return render_template("index.html", password=password)

if __name__ == "__main__":
    app.run(debug=True)