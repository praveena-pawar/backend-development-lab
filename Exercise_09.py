# 9.Build Weather Data API Integration:  
# a. Fetch weather data from a public API.  
# b. Create backend endpoint /weather to return formatted response. 

from flask import Flask, jsonify
import requests

app = Flask(__name__)

@app.route('/weather', methods=['GET'])
def weather():
    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": 12.9716,
        "longitude": 77.5946,
        "current": "temperature_2m,relative_humidity_2m"
    }

    try:
        response = requests.get(url, params=params)
        data = response.json()

        return jsonify({
            "city": "Bengaluru",
            "temperature": data["current"]["temperature_2m"],
            "humidity": data["current"]["relative_humidity_2m"]
        })

    except Exception:
        return jsonify({"message": "Unable to fetch weather"}), 500


if __name__ == '__main__':
    app.run(debug=True)