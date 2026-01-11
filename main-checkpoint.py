import requests
import tkinter as tk
from tkinter import messagebox

# 🔑 Use your API key here
API_KEY = "27f6812c58f95ddc497f77cc4ed3405f"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather():
    city = city_entry.get().strip()

    if not city:
        messagebox.showerror("Error", "Please enter a city name")
        return

    # ✅ Automatically add India country code
    params = {
        "q": f"{city},IN",
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(BASE_URL, params=params, timeout=10)
        data = response.json()

        print(data)  # Debug output

        if str(data.get("cod")) == "200":
            weather_info = (
                f"City: {data['name']}\n"
                f"Temperature: {data['main']['temp']} °C\n"
                f"Condition: {data['weather'][0]['description'].title()}\n"
                f"Humidity: {data['main']['humidity']} %\n"
                f"Wind Speed: {data['wind']['speed']} m/s"
            )
            result_label.config(text=weather_info)
        else:
            messagebox.showerror("Error", data.get("message", "City not found"))

    except requests.exceptions.RequestException:
        messagebox.showerror("Error", "Network error. Check internet connection.")

# ---------------- GUI ----------------
root = tk.Tk()
root.title("Weather App")
root.geometry("420x320")
root.resizable(False, False)

tk.Label(root, text="Weather App 🌤️", font=("Arial", 18, "bold")).pack(pady=10)

tk.Label(root, text="Enter City Name:", font=("Arial", 12)).pack()
city_entry = tk.Entry(root, font=("Arial", 14), width=25)
city_entry.pack(pady=5)

tk.Button(
    root,
    text="Get Weather",
    font=("Arial", 13),
    bg="#4CAF50",
    fg="white",
    command=get_weather
).pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 12), justify="left")
result_label.pack(pady=10)

root.mainloop()
