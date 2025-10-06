from flask import Flask, jsonify
import requests

app = Flask(__name__)

@app.route('/weather/<city>')
def get_weather(city):
    api_key = "demo"  # Replace with your OpenWeatherMap API key
    url = f"https://api.open-meteo.com/v1/forecast?latitude=52.52&longitude=13.41&current_weather=true"
    response = requests.get(url)
    data = response.json()
    return jsonify({
        "city": city,
        "temperature": data["current_weather"]["temperature"],
        "windspeed": data["current_weather"]["windspeed"]
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)
