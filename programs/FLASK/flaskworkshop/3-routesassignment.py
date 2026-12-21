# Assignment

# - /courses — display a list of courses.
# - /admissions — display admission information.
# - /facilities — display college facilities.

# use html in the return to retun

from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to our website!"


@app.route("/courses")
def courses():
    return """
    <h1>Our Courses</h1>
    <ul>
        <li>BCA</li>
        <li>BBA</li>
        <li>B.Com</li>
        <li>BA</li>
    </ul>
    """

@app.route("/admissions")
def admissions():
    return """
    <h1>Admissions</h1>
    <p>Admissions are open for the academic year 2026-27.</p>
    <p>Contact the college office for more details.</p>
    """

@app.route("/facilities")
def facilities():
    return """
    <h1>College Facilities</h1>
    <ul>
        <li>Library</li>
        <li>Computer Lab</li>
        <li>Sports Ground</li>
        <li>Auditorium</li>
    </ul>
    """

if __name__ == "__main__":
    app.run(debug=True)
