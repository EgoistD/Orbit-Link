import requests
import math
from flask import Flask, render_template, request

app = Flask(__name__)

GRAVITY_CONSTANT = 6.67430e-11
EARTH_MASS = 5.972e24
EARTH_RADIUS = 6371000

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/math', methods=['GET', 'POST'])
def calculator():
    velocity = None
    altitude_input = None
    
    if request.method == 'POST':
        try:
            altitude_input = float(request.form.get('altitude'))
            r = EARTH_RADIUS + (altitude_input * 1000)
            velocity = math.sqrt((GRAVITY_CONSTANT * EARTH_MASS) / r)
            velocity = round(velocity, 2)
        except (ValueError, TypeError):
            velocity = "Invalid Input"
            
    return render_template('math.html', result=velocity, altitude=altitude_input)

@app.route('/astronauts')
def manifest():
    try:
        res = requests.get('http://api.open-notify.org/astros.json')
        data = res.json()
        return render_template('astronauts.html', people=data.get('people', []), count=data.get('number', 0))
    except:
        return "Critical Error: Mission Control Unreachable."

if __name__ == '__main__':
    app.run(debug=True)


app=app
