import tkinter as tk
from tkinter import ttk, messagebox
import requests
from datetime import datetime

class WeatherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Weather App")
        self.root.geometry("500x600")
        self.root.resizable(False, False)
        self.root.configure(bg="#1e3a5f")
        
        # API key - You need to get your own from openweathermap.org
        self.api_key = "02779473d232fde162f21db2fe467d24"
        
        # Create UI
        self.create_widgets()
    
    def create_widgets(self):
        # Title
        title = tk.Label(
            self.root,
            text="Weather App",
            font=("Helvetica", 28, "bold"),
            bg="#1e3a5f",
            fg="white"
        )
        title.pack(pady=20)
        
        # Search Frame
        search_frame = tk.Frame(self.root, bg="#1e3a5f")
        search_frame.pack(pady=10)
        
        self.city_entry = tk.Entry(
            search_frame,
            font=("Helvetica", 14),
            width=25,
            relief=tk.FLAT,
            bg="white"
        )
        self.city_entry.pack(side=tk.LEFT, padx=5, ipady=8)
        self.city_entry.bind('<Return>', lambda e: self.get_weather())
        
        search_btn = tk.Button(
            search_frame,
            text="Search",
            font=("Helvetica", 12, "bold"),
            bg="#4CAF50",
            fg="white",
            relief=tk.FLAT,
            cursor="hand2",
            command=self.get_weather,
            padx=20,
            pady=8
        )
        search_btn.pack(side=tk.LEFT)
        
        # Weather Info Frame
        self.info_frame = tk.Frame(self.root, bg="#2c5f8d", relief=tk.RAISED, bd=2)
        self.info_frame.pack(pady=20, padx=30, fill=tk.BOTH, expand=True)
        
        # City Name
        self.city_label = tk.Label(
            self.info_frame,
            text="",
            font=("Helvetica", 24, "bold"),
            bg="#2c5f8d",
            fg="white"
        )
        self.city_label.pack(pady=10)
        
        # Date
        self.date_label = tk.Label(
            self.info_frame,
            text="",
            font=("Helvetica", 12),
            bg="#2c5f8d",
            fg="#d0d0d0"
        )
        self.date_label.pack()
        
        # Temperature
        self.temp_label = tk.Label(
            self.info_frame,
            text="",
            font=("Helvetica", 48, "bold"),
            bg="#2c5f8d",
            fg="white"
        )
        self.temp_label.pack(pady=10)
        
        # Weather Description
        self.desc_label = tk.Label(
            self.info_frame,
            text="",
            font=("Helvetica", 16),
            bg="#2c5f8d",
            fg="white"
        )
        self.desc_label.pack()
        
        # Details Frame
        details_frame = tk.Frame(self.info_frame, bg="#2c5f8d")
        details_frame.pack(pady=20)
        
        # Feels Like
        self.feels_like = tk.Label(
            details_frame,
            text="",
            font=("Helvetica", 11),
            bg="#2c5f8d",
            fg="#d0d0d0"
        )
        self.feels_like.grid(row=0, column=0, padx=15, pady=5)
        
        # Humidity
        self.humidity = tk.Label(
            details_frame,
            text="",
            font=("Helvetica", 11),
            bg="#2c5f8d",
            fg="#d0d0d0"
        )
        self.humidity.grid(row=0, column=1, padx=15, pady=5)
        
        # Wind Speed
        self.wind = tk.Label(
            details_frame,
            text="",
            font=("Helvetica", 11),
            bg="#2c5f8d",
            fg="#d0d0d0"
        )
        self.wind.grid(row=1, column=0, padx=15, pady=5)
        
        # Pressure
        self.pressure = tk.Label(
            details_frame,
            text="",
            font=("Helvetica", 11),
            bg="#2c5f8d",
            fg="#d0d0d0"
        )
        self.pressure.grid(row=1, column=1, padx=15, pady=5)
        
        # Footer
        footer = tk.Label(
            self.root,
            text="Enter a city name and press Search",
            font=("Helvetica", 10),
            bg="#1e3a5f",
            fg="#a0a0a0"
        )
        footer.pack(side=tk.BOTTOM, pady=10)
    
    def get_weather(self):
        city = self.city_entry.get().strip()
        
        if not city:
            messagebox.showwarning("Input Error", "Please enter a city name")
            return
        
        if self.api_key == "YOUR_API_KEY_HERE":
            messagebox.showerror(
                "API Key Missing",
                "Please get a free API key from:\nhttps://openweathermap.org/api\n\nReplace 'YOUR_API_KEY_HERE' in the code with your actual API key."
            )
            return
        
        try:
            # API endpoint
            url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={self.api_key}&units=metric"
            
            # Make request
            response = requests.get(url, timeout=10)
            data = response.json()
            
            if response.status_code == 200:
                # Extract data
                city_name = data['name']
                country = data['sys']['country']
                temp = round(data['main']['temp'])
                feels_like = round(data['main']['feels_like'])
                humidity = data['main']['humidity']
                pressure = data['main']['pressure']
                wind_speed = data['wind']['speed']
                description = data['weather'][0]['description'].capitalize()
                
                # Get current date
                current_date = datetime.now().strftime("%A, %B %d, %Y")
                
                # Update UI
                self.city_label.config(text=f"{city_name}, {country}")
                self.date_label.config(text=current_date)
                self.temp_label.config(text=f"{temp}°C")
                self.desc_label.config(text=description)
                self.feels_like.config(text=f"Feels like: {feels_like}°C")
                self.humidity.config(text=f"Humidity: {humidity}%")
                self.wind.config(text=f"Wind: {wind_speed} m/s")
                self.pressure.config(text=f"Pressure: {pressure} hPa")
                
            elif response.status_code == 404:
                messagebox.showerror("Error", "City not found. Please try again.")
            else:
                messagebox.showerror("Error", f"Error: {data.get('message', 'Unknown error')}")
                
        except requests.exceptions.Timeout:
            messagebox.showerror("Error", "Request timed out. Please check your internet connection.")
        except requests.exceptions.RequestException as e:
            messagebox.showerror("Error", f"Network error: {str(e)}")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = WeatherApp(root)
    root.mainloop()