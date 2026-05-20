from __future__ import annotations

import os
from datetime import datetime

import folium
import pandas as pd
import plotly.express as px
import streamlit as st
from streamlit_js_eval import get_geolocation
from streamlit_folium import st_folium

import storage
from services.openweather import Location, OpenWeatherClient, OpenWeatherError
from ui import hero, inject_css, section


WEATHER_LAYERS = {
    "Temperature": "temp_new",
    "Wind": "wind_new",
    "Clouds": "clouds_new",
    "Precipitation": "precipitation_new",
}

AQI_LABELS = {
    1: ("Very Good", "aqi-good"),
    2: ("Good", "aqi-good"),
    3: ("Average", "aqi-fair"),
    4: ("Bad", "aqi-bad"),
    5: ("Very Bad", "aqi-bad"),
}

LANGUAGE_CODES = {
    "English": "en",
    "Vietnamese": "vi",
}


st.set_page_config(
    page_title="MyWeather",
    page_icon="W",
    layout="wide",
    initial_sidebar_state="expanded",
)


@st.cache_data(ttl=600, show_spinner=False)
def get_locations(api_key: str, city: str, units: str, lang: str) -> list[Location]:
    return OpenWeatherClient(api_key, units, lang).geocode_city(city)


@st.cache_data(ttl=600, show_spinner=False)
def reverse_locations(api_key: str, lat: float, lon: float, units: str, lang: str) -> list[Location]:
    return OpenWeatherClient(api_key, units, lang).reverse_geocode(lat, lon)


@st.cache_data(ttl=300, show_spinner=False)
def get_weather_bundle(api_key: str, lat: float, lon: float, units: str, lang: str) -> tuple[dict, dict, dict]:
    client = OpenWeatherClient(api_key, units, lang)
    return client.current_weather(lat, lon), client.forecast(lat, lon), client.air_pollution(lat, lon)


def fmt_temp(value: float | int | None, units: str) -> str:
    if value is None:
        return "--"
    suffix = "C" if units == "metric" else "F"
    return f"{round(value)} {suffix}"


def fmt_speed(value: float | int | None, units: str) -> str:
    if value is None:
        return "--"
    suffix = "m/s" if units == "metric" else "mph"
    return f"{value:.1f} {suffix}"


def wind_direction(degrees: float | int | None) -> str:
    if degrees is None:
        return "--"
    names = ["North", "Northeast", "East", "Southeast", "South", "Southwest", "West", "Northwest"]
    return names[round(float(degrees) / 45) % 8]


def forecast_frame(forecast: dict) -> pd.DataFrame:
    rows = []
    for item in forecast.get("list", []):
        main = item.get("main", {})
        wind = item.get("wind", {})
        weather = item.get("weather", [{}])[0]
        rows.append(
            {
                "Time": pd.to_datetime(item.get("dt_txt")),
                "Temperature": main.get("temp"),
                "Feels like": main.get("feels_like"),
                "Humidity": main.get("humidity"),
                "Wind": wind.get("speed"),
                "Description": weather.get("description", "").capitalize(),
            }
        )
    return pd.DataFrame(rows)


def render_auth() -> None:
    with st.sidebar:
        st.subheader("Account")
        current_user = st.session_state.get("user")
        if current_user:
            st.success(f"Welcome, {current_user['username']}")
            if st.button("Log out", use_container_width=True):
                st.session_state.pop("user", None)
                st.rerun()
            return

        tab_login, tab_signup = st.tabs(["Log in", "Sign up"])
        with tab_login:
            username = st.text_input("Username", key="login_user")
            password = st.text_input("Password", type="password", key="login_password")
            if st.button("Log in", use_container_width=True):
                user = storage.authenticate(username, password)
                if user:
                    st.session_state.user = dict(user)
                    st.rerun()
                else:
                    st.error("Invalid username or password.")

        with tab_signup:
            username = st.text_input("Username", key="signup_user")
            password = st.text_input("Password", type="password", key="signup_password")
            if st.button("Create account", use_container_width=True):
                ok, message = storage.create_user(username, password)
                if ok:
                    st.success(message)
                else:
                    st.error(message)


def browser_location_to_location(api_key: str, units: str, lang: str) -> Location | None:
    if st.sidebar.button("Use my location (GPS)", type="primary", use_container_width=True):
        st.session_state.request_gps = True

    if not st.session_state.get("request_gps"):
        gps_coords = st.session_state.get("gps_coords")
        if gps_coords:
            return gps_coords
        return None

    with st.sidebar:
        location_payload = get_geolocation(component_key="myweather_browser_geolocation")
    if not location_payload:
        st.sidebar.info("Allow location access in your browser, then wait a moment.")
        return st.session_state.get("gps_coords")

    if "error" in location_payload:
        error = location_payload["error"]
        st.sidebar.error(f"GPS error: {error.get('message', 'Could not get your location.')}")
        st.session_state.request_gps = False
        return st.session_state.get("gps_coords")

    coords = location_payload.get("coords", {})
    lat = coords.get("latitude")
    lon = coords.get("longitude")
    if lat is None or lon is None:
        st.sidebar.warning("GPS did not return usable coordinates.")
        return st.session_state.get("gps_coords")

    lat = float(lat)
    lon = float(lon)
    try:
        matches = reverse_locations(api_key, lat, lon, units, lang)
        gps_location = matches[0] if matches else Location("My Location", "", lat, lon)
    except OpenWeatherError as exc:
        st.sidebar.warning(f"GPS coordinates found, but reverse geocoding failed: {exc}")
        gps_location = Location("My Location", "", lat, lon)

    st.session_state.gps_coords = gps_location
    st.session_state.request_gps = False
    st.sidebar.success(f"Using GPS: {gps_location.label}")
    return gps_location


def resolve_location(api_key: str, units: str, lang: str) -> Location | None:
    st.sidebar.subheader("Location")
    gps_location = browser_location_to_location(api_key, units, lang)
    if gps_location:
        if st.sidebar.button("Clear GPS location", type = "primary", use_container_width=True):
            st.session_state.pop("gps_coords", None)
            st.session_state.request_gps = False
            st.rerun()
        return gps_location

    mode = st.sidebar.radio(
        "Location source",
        ["Search by city", "Use Google Maps coordinates"],
        label_visibility="collapsed",
    )

    if mode == "Use Google Maps coordinates":
        lat = st.sidebar.number_input("Latitude", value=10.7769, format="%.6f")
        lon = st.sidebar.number_input("Longitude", value=106.7009, format="%.6f")
        if st.sidebar.button("Find city from coordinates", type = "primary", use_container_width=True):
            try:
                st.session_state.coordinate_matches = reverse_locations(api_key, lat, lon, units, lang)
            except OpenWeatherError as exc:
                st.sidebar.error(str(exc))

        matches = st.session_state.get("coordinate_matches", [])
        if matches:
            labels = [match.label for match in matches]
            selected = st.sidebar.selectbox("Reverse geocoding result", labels)
            return matches[labels.index(selected)]
        return Location("Ho Chi Minh City", "VN", lat, lon)

    city = st.sidebar.text_input("City", value=st.session_state.get("selected_city", "Ho Chi Minh City"))
    if city:
        try:
            matches = get_locations(api_key, city, units, lang)
        except OpenWeatherError as exc:
            st.sidebar.error(str(exc))
            return None

        if not matches:
            st.sidebar.warning("No matching city found.")
            return None

        labels = [match.label for match in matches]
        selected = st.sidebar.selectbox("Choose the correct location", labels)
        return matches[labels.index(selected)]

    return None


def render_current_weather(current: dict, units: str) -> None:
    main = current.get("main", {})
    wind = current.get("wind", {})
    clouds = current.get("clouds", {})
    weather = current.get("weather", [{}])[0]
    sunrise = datetime.fromtimestamp(current.get("sys", {}).get("sunrise", 0)).strftime("%H:%M")
    sunset = datetime.fromtimestamp(current.get("sys", {}).get("sunset", 0)).strftime("%H:%M")
    weather_group = weather.get("main") or weather.get("description", "")

    section("Weather widgets")
    cols = st.columns(5)
    cols[0].metric("Temperature", fmt_temp(main.get("temp"), units), weather_group.capitalize())
    cols[1].metric("Feels like", fmt_temp(main.get("feels_like"), units))
    cols[2].metric("Humidity", f"{main.get('humidity', '--')}%")
    cols[3].metric("Wind", fmt_speed(wind.get("speed"), units), wind_direction(wind.get("deg")))
    cols[4].metric("Clouds", f"{clouds.get('all', '--')}%")

    cols = st.columns(4)
    cols[0].metric("Pressure", f"{main.get('pressure', '--')} hPa")
    cols[1].metric("Visibility", f"{current.get('visibility', 0) / 1000:.1f} km")
    cols[2].metric("Sunrise", sunrise)
    cols[3].metric("Sunset", sunset)


def render_air_quality(air: dict) -> None:
    section("Air quality")
    item = (air.get("list") or [{}])[0]
    aqi = item.get("main", {}).get("aqi")
    label, css_class = AQI_LABELS.get(aqi, ("Unknown", "aqi-fair"))
    components = item.get("components", {})

    st.markdown(
        f"AQI score: <span class='{css_class}'>{aqi or '--'} - {label}</span>",
        unsafe_allow_html=True,
    )
    cols = st.columns(6)
    for col, key in zip(cols, ["co", "no2", "o3", "pm2_5", "pm10", "so2"]):
        col.metric(f"{key.upper().replace('_', '.')} (ug/m3)", f"{components.get(key, 0):.2f}")


def render_map(client: OpenWeatherClient, location: Location) -> None:
    section("Weather map")
    layer_names = st.multiselect(
        "Map layers",
        list(WEATHER_LAYERS.keys()),
        default=["Temperature", "Wind", "Clouds"],
    )

    weather_map = folium.Map(location=[location.lat, location.lon], zoom_start=8, tiles="CartoDB positron")
    folium.Marker(
        [location.lat, location.lon],
        tooltip=location.label,
        popup=f"{location.name}, {location.country}<br>{location.lat:.4f}, {location.lon:.4f}",
    ).add_to(weather_map)

    for layer_name in layer_names:
        folium.raster_layers.TileLayer(
            tiles=client.tile_url(WEATHER_LAYERS[layer_name]),
            attr="OpenWeatherMap",
            name=layer_name,
            overlay=True,
            control=True,
            opacity=0.55,
        ).add_to(weather_map)

    folium.LayerControl(collapsed=False).add_to(weather_map)
    st_folium(weather_map, height=470, use_container_width=True)


def render_forecast(forecast: dict, units: str) -> None:
    section("5-day / 3-hour forecast")
    df = forecast_frame(forecast)
    if df.empty:
        st.info("No forecast data is available.")
        return

    tab_temp, tab_humidity, tab_wind, tab_table = st.tabs(["Temperature", "Humidity", "Wind", "Data table"])
    with tab_temp:
        fig = px.line(
            df,
            x="Time",
            y=["Temperature", "Feels like"],
            markers=True,
            labels={"value": "Temperature", "variable": "Metric"},
            color_discrete_sequence=["#0ea5e9", "#f97316"],
        )
        fig.update_layout(height=380, legend_title_text="", margin=dict(l=10, r=10, t=20, b=10))
        st.plotly_chart(fig, use_container_width=True)
    with tab_humidity:
        fig = px.bar(df, x="Time", y="Humidity", color_discrete_sequence=["#14b8a6"])
        fig.update_layout(height=360, yaxis_title="%", margin=dict(l=10, r=10, t=20, b=10))
        st.plotly_chart(fig, use_container_width=True)
    with tab_wind:
        fig = px.area(df, x="Time", y="Wind", color_discrete_sequence=["#475569"])
        fig.update_layout(
            height=360,
            yaxis_title="m/s" if units == "metric" else "mph",
            margin=dict(l=10, r=10, t=20, b=10),
        )
        st.plotly_chart(fig, use_container_width=True)
    with tab_table:
        st.dataframe(df, use_container_width=True, hide_index=True)


def render_favorites(location: Location) -> None:
    user = st.session_state.get("user")
    section("Favorite cities")
    if not user:
        st.info("Log in to save and manage your favorite cities.")
        return

    col_add, _ = st.columns([1, 3])
    with col_add:
        if st.button("Save current city", use_container_width=True):
            storage.add_favorite(user["id"], location.name, location.country, location.lat, location.lon)
            st.success("City saved.")

    favorites = storage.list_favorites(user["id"])
    if not favorites:
        st.caption("No favorite cities yet.")
        return

    for favorite in favorites:
        cols = st.columns([3, 2, 1])
        cols[0].write(f"**{favorite['city']}, {favorite['country']}**")
        cols[1].caption(f"{favorite['lat']:.4f}, {favorite['lon']:.4f}")
        if cols[2].button("Delete", key=f"delete_{favorite['id']}", use_container_width=True):
            storage.delete_favorite(user["id"], favorite["id"])
            st.rerun()


def main() -> None:
    storage.init_db()
    inject_css()

    with st.sidebar:
        st.title("MyWeather")
        api_key = st.text_input(
            "OpenWeather API key",
            value=os.getenv("OPENWEATHER_API_KEY", ""),
            type="password",
            help="Create an API key at OpenWeather: https://home.openweathermap.org/users/sign_in",
        )
        units_label = st.radio("Units", ["Metric", "Imperial"], horizontal=True)
        units = "metric" if units_label == "Metric" else "imperial"
        language_label = st.selectbox("Weather description language", list(LANGUAGE_CODES), index=0)
        lang = LANGUAGE_CODES[language_label]

    render_auth()
    hero()

    client = OpenWeatherClient(api_key, units, lang)
    location = resolve_location(api_key, units, lang)
    if not location:
        st.stop()

    st.session_state.selected_city = location.name
    st.caption(
        f"Current location: **{location.label}** | ISO 3166-1 alpha-2 country code: **{location.country}** | "
        f"Coordinates: **{location.lat:.5f}, {location.lon:.5f}**"
    )

    try:
        current, forecast, air = get_weather_bundle(api_key, location.lat, location.lon, units, lang)
    except OpenWeatherError as exc:
        st.error(str(exc))
        st.info("Enter a valid OpenWeather API key in the sidebar to load live data.")
        st.stop()

    render_current_weather(current, units)
    render_air_quality(air)
    render_map(client, location)
    render_forecast(forecast, units)
    render_favorites(location)


if __name__ == "__main__":
    main()
