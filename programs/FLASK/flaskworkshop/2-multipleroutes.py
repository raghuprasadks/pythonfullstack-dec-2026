from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to our website!"


@app.route("/about")
def about():
    return "This is the About page."

@app.route("/contact")
def contact():
    return "Contact us at college@example.com"


if __name__ == "__main__":
    app.run(debug=True)
