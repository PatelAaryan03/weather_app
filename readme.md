# Weather Studio

A Streamlit weather dashboard that shows current conditions for a city using the OpenWeatherMap Current Weather API.

## Features

- Search for a city and view its current weather.
- See temperature, feels-like temperature, daily high and low, humidity, wind speed, pressure, and visibility.
- Explore a dark dashboard with animated aurora and starfield effects.
- Supports reduced-motion preferences.

## Requirements

- Python 3
- An OpenWeatherMap API key

## Setup

1. Open a terminal in the project directory.
2. Create and activate a virtual environment:

   **macOS / Linux**

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

   **Windows PowerShell**

   ```powershell
   py -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

3. Install the project dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the project directory and add your API key:

   ```env
   WEATHER_API_KEY=your_openweathermap_api_key
   ```

   Keep the key private. `.env` is listed in `.gitignore`; do not commit it.

## Run the app

With the virtual environment activated, run:

```bash
streamlit run app.py
```

Streamlit will print a local URL (usually `http://localhost:8501`) where you can open the dashboard.

## Project files

- `app.py` — Streamlit interface and weather API request.
- `requirements.txt` — Python dependencies.
- `.gitignore` — excludes local secrets and the virtual environment.
