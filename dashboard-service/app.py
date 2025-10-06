
from flask import Flask, render_template, request
import requests

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    weather_data = None
    if request.method == 'POST':
        city = request.form['city']
        weather_url = f"http://weather-service:5001/weather/{city}"  # Internal DNS in Kubernetes
        res = requests.get(weather_url)
        weather_data = res.json()
    return render_template('index.html', weather=weather_data)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
