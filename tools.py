import requests

def calculator(expression:str):
    try:
        return str(eval(expression))
    except Exception:
        return "Invalid expression"



def get_weather(city: str):
    try:
        city = city.strip().title()
        url = f"https://wttr.in/{city}?format=j1"

        response = requests.get(url)

        # Check if response is OK
        if response.status_code != 200:
            return "Error: Unable to fetch weather data"

        # Try parsing JSON safely
        try:
            data = response.json()
        except:
            return "Invalid response from weather service"

        # Validate structure
        if "current_condition" not in data:
            return f"City '{city}' not found"

        current = data["current_condition"][0]

        temp = current["temp_C"]
        desc = current["weatherDesc"][0]["value"]

        return f"{city}: {temp}°C, {desc}"

    except Exception as e:
        return f"Error fetching weather: {str(e)}"