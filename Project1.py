# What this project does (in simple words):
#   1. You type a city name
#   2. It asks a FREE weather website for that city's weather
#   3. It saves the result into a file on your computer
#   4. You can view all your saved weather records anytime
#
# No installation needed! Only uses Python's built-in tools.
# ============================================================
 
 
# --- STEP 0: Import tools we need ---
# Python comes with many built-in "tools" (called modules).
# We just need to "import" (activate) the ones we'll use.
 
import json            # Tool to work with JSON data (a way to store/send data)
import urllib.request  # Tool to make requests to websites (like a browser, but in code)
import urllib.parse    # Tool to prepare text for use in a web URL
import os              # Tool to work with files on your computer
from datetime import datetime  # Tool to get the current date and time
 
 
# --- STEP 1: Set the save file name ---
# This is the file where we'll save all weather data.
# It will be created automatically in the same folder as this script.
 
SAVE_FILE = "weather_data.json"
 
 
# ============================================================
# FUNCTION 1: Find the coordinates of a city
# ============================================================
# Why do we need this?
# The weather API needs latitude & longitude (numbers), not a city name.
# So first we convert the city name to coordinates.
 
def get_coordinates(city_name):
 
    # urllib.parse.quote() makes the city name "URL safe"
    # Example: "New York" becomes "New%20York" (spaces aren't allowed in URLs)
    encoded_city = urllib.parse.quote(city_name)
 
    # Build the URL we want to call (like typing a link in your browser)
    url = "https://geocoding-api.open-meteo.com/v1/search?name=" + encoded_city + "&count=1"
 
    # Open the URL and read the response
    # "with" automatically closes the connection when done (good practice)
    with urllib.request.urlopen(url) as response:
        # response.read() gives us raw bytes
        # .decode() turns bytes into readable text
        # json.loads() turns that text into a Python dictionary
        data = json.loads(response.read().decode())
 
    # If no city was found, the "results" list will be empty
    if not data.get("results"):
        print("City not found. Please check the spelling.")
        return None   # None means "nothing found, stop here"
 
    # Take the first result (best match)
    result = data["results"][0]
 
    # Print confirmation so the user knows what was found
    print("Found:", result["name"] + ",", result.get("country", ""))
 
    # Return the 4 pieces of info we need
    return result["latitude"], result["longitude"], result["name"], result.get("country", "")
 
 
# ============================================================
# FUNCTION 2: Fetch the actual weather using coordinates
# ============================================================
# Now that we have lat & lon, we ask Open-Meteo for the weather.
 
def fetch_weather(latitude, longitude):
 
    # Build the URL with the coordinates + what data we want
    url = (
        "https://api.open-meteo.com/v1/forecast?"
        "latitude=" + str(latitude) +
        "&longitude=" + str(longitude) +
        "&current=temperature_2m,"     # Current temperature
        "apparent_temperature,"        # "Feels like" temperature
        "relative_humidity_2m,"        # Humidity percentage
        "wind_speed_10m,"              # Wind speed
        "weather_code"                 # A number that describes the weather
    )
 
    # Make the request and read the response
    with urllib.request.urlopen(url) as response:
        data = json.loads(response.read().decode())
 
    # The weather info is inside data["current"]
    # We pull it out into a simpler variable
    current = data["current"]
 
    return current   # Return just the current weather part
 
 
# ============================================================
# FUNCTION 3: Convert weather code to plain English
# ============================================================
# The API gives us a number like 0, 2, 61...
# We convert it to something readable like "Clear sky"
 
def describe_weather(code):
 
    # A dictionary maps: code number -> description
    descriptions = {
        0:  "Clear sky",
        1:  "Mainly clear",
        2:  "Partly cloudy",
        3:  "Overcast",
        45: "Foggy",
        51: "Light drizzle",
        61: "Light rain",
        63: "Rain",
        65: "Heavy rain",
        71: "Light snow",
        80: "Showers",
        95: "Thunderstorm",
    }
 
    # .get(code, "...") looks up 'code' in the dictionary.
    # If the code isn't in our list, it returns the default text.
    return descriptions.get(code, "Weather code " + str(code))
 
 
# ============================================================
# FUNCTION 4: Save weather data to a JSON file
# ============================================================
 
def save_to_file(record):
 
    # --- Load existing records from the file (if it exists) ---
    if os.path.exists(SAVE_FILE):
        with open(SAVE_FILE, "r") as file:   # "r" = read mode
            all_records = json.load(file)
    else:
        all_records = []   # File doesn't exist yet? Start with an empty list
 
    # --- Add the new record to our list ---
    all_records.append(record)
 
    # --- Write the updated list back to the file ---
    with open(SAVE_FILE, "w") as file:   # "w" = write mode (replaces file content)
        json.dump(all_records, file, indent=2)
        # indent=2 makes the JSON file nicely formatted and easy to read
 
    print("Saved! Total records:", len(all_records))
 
 
# ============================================================
# FUNCTION 5: Show all saved records
# ============================================================
 
def show_saved_records():
 
    # Check if the save file exists yet
    if not os.path.exists(SAVE_FILE):
        print("No saved data yet. Fetch some weather first!")
        return
 
    with open(SAVE_FILE, "r") as file:
        all_records = json.load(file)
 
    if len(all_records) == 0:
        print("The file is empty.")
        return
 
    print("\n--- Your Saved Weather Records ---")
 
    # Loop through each record and print it
    # enumerate() gives us a counter (i) alongside each item
    # start=1 means we count from 1 instead of 0
    for i, record in enumerate(all_records, start=1):
        print(f"\nRecord #{i}")
        print("  City       :", record["city"] + ",", record["country"])
        print("  Saved at   :", record["saved_at"])
        print("  Temperature:", record["temperature"], "C")
        print("  Feels Like :", record["feels_like"], "C")
        print("  Humidity   :", record["humidity"], "%")
        print("  Wind Speed :", record["wind_speed"], "km/h")
        print("  Condition  :", record["condition"])
 
 
# ============================================================
# MAIN PROGRAM — this is where everything comes together
# ============================================================
 
def main():
 
    print("\n================================")
    print("    Weather Fetcher + Saver")
    print("================================")
 
    # "while True" keeps the menu running until the user chooses to quit
    while True:
 
        print("\nWhat do you want to do?")
        print("  1 - Fetch weather for a city")
        print("  2 - View saved records")
        print("  3 - Quit")
 
        # input() pauses and waits for the user to type something
        # .strip() removes any accidental spaces they might have typed
        choice = input("\nEnter 1, 2, or 3: ").strip()
 
        # ---- Option 1: Fetch weather ----
        if choice == "1":
 
            city = input("Enter city name: ").strip()
 
            if city == "":
                print("You didn't type anything. Try again.")
                continue   # Skip back to the top of the while loop
 
            print("\nSearching for", city + "...")
 
            # Call Function 1 — get the coordinates
            result = get_coordinates(city)
 
            if result is None:
                continue   # City not found, go back to the menu
 
            # Unpack the 4 values returned from get_coordinates()
            latitude, longitude, city_name, country = result
 
            print("Getting weather data...")
 
            # Call Function 2 — fetch the weather
            weather = fetch_weather(latitude, longitude)
 
            # Build a dictionary to store this weather snapshot
            # datetime.now().strftime() formats the current date/time as readable text
            record = {
                "city":        city_name,
                "country":     country,
                "saved_at":    datetime.now().strftime("%Y-%m-%d %H:%M"),
                "temperature": weather["temperature_2m"],
                "feels_like":  weather["apparent_temperature"],
                "humidity":    weather["relative_humidity_2m"],
                "wind_speed":  weather["wind_speed_10m"],
                "condition":   describe_weather(weather["weather_code"]),
            }
 
            # Print the result on screen
            print("\n--- Weather in", city_name + ",", country, "---")
            print("  Temperature :", record["temperature"], "C")
            print("  Feels Like  :", record["feels_like"], "C")
            print("  Humidity    :", record["humidity"], "%")
            print("  Wind Speed  :", record["wind_speed"], "km/h")
            print("  Condition   :", record["condition"])
 
            # Call Function 4 — save to file
            save_to_file(record)
 
        # ---- Option 2: View saved records ----
        elif choice == "2":
            show_saved_records()
 
        # ---- Option 3: Quit ----
        elif choice == "3":
            print("\nGoodbye!")
            break   # "break" exits the while loop
 
        # ---- Anything else is invalid ----
        else:
            print("Please enter 1, 2, or 3.")
 
 
# ============================================================
# Standard Python entry point.
# "if __name__ == '__main__'" means:
#   Only run main() when THIS file is run directly.
#   If another file imports this one, main() won't run automatically.
# ============================================================
 
if __name__ == "__main__":
    main()