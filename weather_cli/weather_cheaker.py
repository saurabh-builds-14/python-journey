from urllib.parse import quote
import requests


def get_weather(city: str) -> None:
    url = f"https://wttr.in/{quote(city)}?format=j1"
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    data = response.json()
    current = data["current_condition"][0]
    temp_c = current["temp_C"]
    condition = current["weatherDesc"][0]["value"]

    print(f"\nWeather in {city.title()}")
    print(f"Temperature : {temp_c}°C")
    print(f"Condition   : {condition}")


if __name__ == "__main__":
    city_name = input("Enter city name: ").strip()
    if not city_name:
        print("Please enter a valid city name.")
    else:
        try:
            get_weather(city_name)
        except requests.RequestException as err:
            print(f"Network or API error: {err}")
        except (KeyError, IndexError, ValueError):
            print(f"Could not parse weather data for '{city_name}'.")