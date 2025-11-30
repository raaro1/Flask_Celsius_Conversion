from flask import Flask

app = Flask(__name__)


@app.route('/')
def hello_world():
    return 'Hello World :)'

@app.route('/greet')
@app.route('/greet/<name>')
def greet(name=""):
    return f'Hello {name}'

@app.route('/celsius/<celsius>')
def convert_celsius(celsius):
    """Convert Celsius to Fahrenheit"""
    celsius = float(celsius)
    fahrenheit = celsius * 9.0 / 5 + 32
    return f"Result: {fahrenheit:.2f} F"


if __name__ == '__main__':
    app.run()
