#pip install flask

from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to our website!"

if __name__ == "__main__":
    app.run(debug=True)


# A route is a URL path connected to a Python function.
# When a user visits that URL, Flask executes the corresponding function and returns its response.