# MyWeather Streamlit

A Streamlit weather dashboard powered by OpenWeather API.

## Run The App

1. Create an API key at OpenWeather: https://home.openweathermap.org/users/sign_in
2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Start Streamlit:

```powershell
streamlit run app.py
```

You can enter the API key in the sidebar or set it as an environment variable:

```powershell
$env:OPENWEATHER_API_KEY="your_api_key"
streamlit run app.py
```

## Features

- Resolve city name and ISO 3166-1 alpha-2 country code from coordinates.
- Use browser GPS to load weather for your current location.
- View current weather by city.
- Show weather map layers for temperature, wind, clouds, and precipitation.
- Display air quality data.
- Weather widgets as metric cards.
- 5-day / 3-hour forecast charts for temperature, humidity, and wind.
- Local sign up / log in and favorite city management with SQLite.
- Dedicated Dashboard and Profile pages.
- Change password and delete account with related favorite places.
- Open a saved favorite place directly in the Dashboard.

## Screenshots

If app screenshots are available, place them in `docs/screenshots/` and reference them like this:

```markdown
![MyWeather Dashboard](docs/screenshots/dashboard.png)
![MyWeather Profile](docs/screenshots/profile.png)
```

The notebook uses `../docs/screenshots/...` paths because it is stored inside the `notebooks/` folder.
