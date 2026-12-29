from flask import Flask
app = Flask(__name__)
@app.route('/')
def welcome():
    return 'Welcome to the Flask Calculator!'
@app.route('/add/<int:num1>/<int:num2>')
def add(num1, num2):
    result = num1 + num2
    #return "the sum of "+num1+" and "+num2+" is "+result
    return f'The sum of {num1} and {num2} is {result}.'
@app.route('/subtract/<int:num1>/<int:num2>')
def subtract(num1, num2):
    result = num1 - num2
    #return "the difference of "+num1+" and "+num2+" is "+result
    formatted_result = f'The difference of {num1} and {num2} is {result}.'
    return f'<h1>{formatted_result}</h1>'

if __name__ == '__main__':
    app.run(debug=True)