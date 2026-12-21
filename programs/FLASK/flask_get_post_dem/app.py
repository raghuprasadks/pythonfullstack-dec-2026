
# from flask import Flask, request

# app = Flask(__name__)

# @app.route("/demo", methods=["GET", "POST"])
# def demo():
#     if request.method == "POST":
#         name = request.form.get("name", "")
#         return "Hello " + name

#     return """
#         <form method="POST">
#             <label>Enter your name:</label>
#             <input type="text" name="name" required>
#             <button type="submit">Submit</button>
#         </form>
#     """

# if __name__ == "__main__":
#     app.run(debug=True)



# from flask import Flask, render_template

# app = Flask(__name__)

# @app.route("/")
# def home():
#     return """
#         <h1>ABC College</h1>
#         <a href="/contact">Contact Us</a><br><br>
#         <a href="/register">Student Registration</a>
#     """

# @app.route("/contact")
# def contact():
#     return render_template("contact.html")

# @app.route("/register")
# def register():
#     return render_template("registration.html")

# if __name__ == "__main__":
#     app.run(debug=True)



from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return """
        <h1>ABC College</h1>
        <a href="/contact">Contact Us</a><br><br>
        <a href="/register">Student Registration</a>
    """

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        message = request.form.get("message")

        return f"""
            <h1>Message Received</h1>
            <p>Name: {name}</p>
            <p>Email: {email}</p>
            <p>Message: {message}</p>
            <a href="/contact">Go Back</a>
        """

    return render_template("contact.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        course = request.form.get("course")

        return f"""
            <h1>Registration Successful!</h1>
            <p>Name: {name}</p>
            <p>Email: {email}</p>
            <p>Course: {course}</p>
            <a href="/register">Go Back</a>
        """

    return render_template("registration.html")


if __name__ == "__main__":
    app.run(debug=True)
