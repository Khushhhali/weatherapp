import requests
import tkinter as tk
from tkinter import messagebox

# ================================
# API CONFIGURATION
# ================================
API_KEY = "27f6812c58f95ddc497f77cc4ed3405f"   # 🔴 REQUIRED
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

# ================================
# ch
# ================================
def get_weather():
    city = city_entry.get().strip()

    if not city:
        messagebox.showerror("Error", "Please enter a city name")
        return

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(BASE_URL, params=params)
        data = response.json()

        # ✅ SUCCESS RESPONSE
        if response.status_code == 200 and "main" in data:
            weather_text = (
                f"City: {data['name']}\n"
                f"Temperature: {data['main']['temp']} °C\n"
                f"Condition: {data['weather'][0]['description'].title()}\n"
                f"Humidity: {data['main']['humidity']} %\n"
                f"Wind Speed: {data['wind']['speed']} m/s"
            )
            result_label.config(text=weather_text)

        # ❌ API KEY ERROR
        elif response.status_code == 401:
            messagebox.showerror(
                "API Error",
                "Invalid API Key.\nPlease check your OpenWeatherMap API key."
            )

        # ❌ CITY NOT FOUND
        elif response.status_code == 404:
            messagebox.showerror(
                "City Error",
                "City not found.\nTry correct spelling (e.g., Delhi, London)."
            )

        # ❌ OTHER ERRORS
        else:
            messagebox.showerror("Error", data.get("message", "Something went wrong"))

    except requests.exceptions.RequestException:
        messagebox.showerror("Network Error", "Please check your internet connection")

# ================================
# GUI
# ================================
root = tk.Tk()
root.title("Weather App")
root.geometry("420x320")
root.resizable(False, False)

tk.Label(root, text="Weather App", font=("Arial", 18, "bold")).pack(pady=10)

tk.Label(root, text="Enter City Name:", font=("Arial", 12)).pack()
city_entry = tk.Entry(root, font=("Arial", 14), width=25)
city_entry.pack(pady=5)

tk.Button(
    root,
    text="Get Weather",
    font=("Arial", 12),
    command=get_weather
).pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 11), justify="left")
result_label.pack(pady=10)

root.mainloop()
