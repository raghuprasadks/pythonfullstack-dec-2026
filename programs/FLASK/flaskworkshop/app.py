
# from flask import Flask, render_template

# app = Flask(__name__)

# @app.route("/")
# def home():
#     return render_template("index.html")

# if __name__ == "__main__":
#     app.run(debug=True)



from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template(
        "index.html",
        college="ABC College",
        location="Bengaluru"
    )

@app.route("/courses")
def courses():
    course_list = ["BCA", "BBA", "B.Com", "BA"]

    return render_template(
        "courses.html",
        courses=course_list
    )

# @app.route("/facilities")
# def facilities():
#     facility_list = [
#         "Library",
#         "Computer Lab",
#         "Sports Ground",
#         "Auditorium"
#     ]

#     return render_template(
#         "facilities.html",
#         facilities=facility_list
#     )

if __name__ == "__main__":
    app.run(debug=True)


# assignment

# facilities = [
#     "Library",
#     "Computer Lab",
#     "Sports Ground",
#     "Auditorium"
# ]