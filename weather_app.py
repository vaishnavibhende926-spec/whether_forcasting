import tkinter as tk
from tkinter import messagebox
import requests

API_KEY = "49eaea1e6add3c2577bbf0192362eb3d"

def get_weather():
    city = city_entry.get()

    if city == "":
        messagebox.showerror("Error", "Please enter city name")
        return

    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    try:
        response = requests.get(url)
        data = response.json()

        if data["cod"] != 200:
            messagebox.showerror("Error", "City not found")
            return

        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        pressure = data["main"]["pressure"]
        wind = data["wind"]["speed"]
        description = data["weather"][0]["description"]

        result = f"""
City: {city}

Temperature: {temp} °C
Humidity: {humidity} %
Pressure: {pressure} hPa
Wind Speed: {wind} m/s

Condition: {description}
"""
        result_label.config(text=result)

    except:
        messagebox.showerror("Error", "Network problem")

# GUI
root = tk.Tk()
root.title("Advanced Weather App")
root.geometry("420x420")
root.config(bg="lightblue")

title = tk.Label(root, text="Weather Forecast App", font=("Arial", 20, "bold"), bg="lightblue")
title.pack(pady=10)

city_label = tk.Label(root, text="Enter City Name", font=("Arial", 12), bg="lightblue")
city_label.pack()

city_entry = tk.Entry(root, width=30)
city_entry.pack(pady=5)

search_btn = tk.Button(root, text="Get Weather", command=get_weather)
search_btn.pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 12), bg="lightblue", justify="left")
result_label.pack(pady=20)

root.mainloop()