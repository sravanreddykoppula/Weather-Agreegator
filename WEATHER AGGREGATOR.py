from flask import Flask, request, render_template_string
import requests

app = Flask(__name__)

API_KEY = "YOUR_OPENWEATHER_API_KEY"

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Weather Aggregator</title>
</head>
<body>
    <h1>Weather Aggregator</h1>

    <form method="POST">
        <input type="text" name="city" placeholder="Enter City" required>
        <button type="submit">Get Weather</button>
    </form>

    {% if weather %}
        <h2>{{ weather.city }}</h2>
        <p>Temperature: {{ weather.temp }} °C</p>
        <p>Humidity: {{ weather.humidity }}%</p>
        <p>Condition: {{ weather.condition }}</p>
    {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():

    weather = None

    if request.method == "POST":
        city = request.form["city"]

        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

        response = requests.get(url).json()

        if response.get("cod") == 200:
            weather = {
                "city": response["name"],
                "temp": response["main"]["temp"],
                "humidity": response["main"]["humidity"],
                "condition": response["weather"][0]["description"]
            }

    return render_template_string(HTML, weather=weather)

if __name__ == "__main__":
    app.run(debug=True)