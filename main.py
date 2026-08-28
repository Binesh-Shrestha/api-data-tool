import requests
from datetime import datetime

JOKE_API = "https://official-joke-api.appspot.com/random_joke"
WEATHER_API = (
    "https://api.open-meteo.com/v1/forecast"
    "?latitude=40.71&longitude=-74.00&current_weather=true"
)


def get_joke():
    response = requests.get(JOKE_API, timeout=10)

    if response.status_code != 200:
        print("Error: Failed to retrieve joke data.")
        return None

    data = response.json()
    return data["setup"], data["punchline"]


def get_weather():
    response = requests.get(WEATHER_API, timeout=10)

    if response.status_code != 200:
        print("Error: Failed to retrieve weather data.")
        return None

    data = response.json()
    current_weather = data["current_weather"]

    return current_weather["temperature"], current_weather["windspeed"]


def main():
    joke = get_joke()

    if joke is None:
        return

    weather = get_weather()

    if weather is None:
        return

    setup, punchline = joke
    temperature, windspeed = weather

    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    summary = (
        f"Date and Time: {current_time}\n"
        f"Joke: {setup}\n"
        f"Punchline: {punchline}\n"
        f"Weather - Temperature: {temperature}°C, "
        f"Wind Speed: {windspeed} km/h\n"
    )

    print("\n" + summary)

    with open("log.txt", "a", encoding="utf-8") as log_file:
        log_file.write(summary)
        log_file.write("-" * 50 + "\n")


if __name__ == "__main__":
    main()