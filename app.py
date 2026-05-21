from __future__ import annotations

import os
import random
from datetime import datetime
from html import escape
from textwrap import dedent

import folium
import pandas as pd
import plotly.express as px
import streamlit as st
from streamlit_js_eval import get_geolocation
from streamlit_folium import st_folium

import storage
from services.openweather import Location, OpenWeatherClient, OpenWeatherError
from ui import inject_css, section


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

LANGUAGE_CODES = {"English": "en", "Vietnamese": "vi"}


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


def weather_icon_url(weather: dict) -> str:
    icon = weather.get("icon", "01d")
    return f"https://openweathermap.org/img/wn/{icon}@2x.png"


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


def render_metric_card(title: str, value: str, caption: str = "", icon_url: str | None = None) -> None:
    icon_html = f'<img class="metric-icon-img" src="{escape(icon_url)}" alt="">' if icon_url else "<span></span>"
    seed = sum(ord(ch) for ch in f"{title}-{value}-{caption}")
    rng = random.Random(seed)
    glow_x = rng.randint(-26, 82)
    glow_y = rng.randint(-34, 86)
    glow_size = rng.randint(88, 138)
    glow_hue = rng.choice(["14,165,233", "45,212,191", "125,211,252", "59,130,246"])
    style = (
        f"--glow-x:{glow_x}%;--glow-y:{glow_y}%;--glow-size:{glow_size}px;"
        f"--glow-color:rgba({glow_hue},.18);"
    )
    st.html(
        dedent(
            f"""
        <div class="weather-card" style="{style}">
            <div class="weather-card-top">
                <span>{escape(title)}</span>
                {icon_html}
            </div>
            <div class="weather-card-value">{escape(value)}</div>
            <div class="weather-card-caption">{escape(caption)}</div>
        </div>
        """
        )
    )


def render_weather_scene(current: dict, location: Location, units: str) -> None:
    main = current.get("main", {})
    wind = current.get("wind", {})
    weather = current.get("weather", [{}])[0]
    description = weather.get("description", "Weather").capitalize()
    icon_url = weather_icon_url(weather)
    st.html(
        dedent(
            f"""
        <section class="weather-scene">
            <div class="scene-copy">
                <div class="scene-kicker">Live weather</div>
                <h1>{escape(location.name)}</h1>
                <p>{escape(description)} in {escape(location.country or "your selected location")}</p>
                <div class="scene-meta">
                    <span>{fmt_temp(main.get("feels_like"), units)} feels like</span>
                    <span>{fmt_speed(wind.get("speed"), units)} wind</span>
                    <span>{main.get("humidity", "--")}% humidity</span>
                </div>
            </div>
            <div class="scene-weather">
                <div class="sun-disc"></div>
                <div class="cloud cloud-a"><span></span></div>
                <div class="cloud cloud-b"><span></span></div>
                <img class="scene-icon" src="{escape(icon_url)}" alt="">
                <div class="scene-temp">{fmt_temp(main.get("temp"), units)}</div>
            </div>
        </section>
        """
        )
    )


def render_empty_dashboard() -> None:
    st.html(
        dedent(
            """
        <section class="weather-scene empty-scene">
            <div class="scene-copy">
                <div class="scene-kicker">MyWeather</div>
                <h1>Ready for your forecast</h1>
                <p>Add your OpenWeather API key, then search a city, use GPS, or pick a saved place.</p>
                <div class="scene-meta">
                    <span>Current weather</span>
                    <span>Air quality</span>
                    <span>5-day forecast</span>
                </div>
            </div>
            <div class="scene-weather">
                <div class="sun-disc"></div>
                <div class="cloud cloud-a"><span></span></div>
                <div class="cloud cloud-b"><span></span></div>
                <div class="scene-temp">-- C</div>
            </div>
        </section>
        <div class="empty-guide">
            <div>
                <strong>1. Enter API key</strong>
                <span>Paste your OpenWeather key in the sidebar.</span>
            </div>
            <div>
                <strong>2. Choose a place</strong>
                <span>Search city, GPS, coordinates, or favorite place.</span>
            </div>
            <div>
                <strong>3. Save it</strong>
                <span>Keep useful places in your Profile page.</span>
            </div>
        </div>
        """
        )
    )


def browser_location_to_location(api_key: str, units: str, lang: str) -> Location | None:
    if st.sidebar.button("Use my location (GPS)", type="primary", use_container_width=True):
        st.session_state.request_gps = True

    if not st.session_state.get("request_gps"):
        return st.session_state.get("gps_coords")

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


def favorite_to_location(favorite) -> Location:
    return Location(
        name=favorite["city"],
        country=favorite["country"],
        lat=float(favorite["lat"]),
        lon=float(favorite["lon"]),
    )


def resolve_location(api_key: str, units: str, lang: str) -> Location | None:
    st.sidebar.subheader("Location")
    gps_location = browser_location_to_location(api_key, units, lang)
    if gps_location:
        if st.sidebar.button("Clear GPS location", use_container_width=True):
            st.session_state.pop("gps_coords", None)
            st.session_state.request_gps = False
            st.rerun()
        return gps_location

    user = st.session_state.get("user")
    favorites = storage.list_favorites(user["id"]) if user else []
    sources = ["Search by city", "Use Google Maps coordinates"]
    if favorites:
        sources.insert(0, "Favorite place")

    source_index = 0
    if st.session_state.get("selected_favorite_id") and "Favorite place" in sources:
        source_index = sources.index("Favorite place")
    mode = st.sidebar.radio("Location source", sources, index=source_index, label_visibility="collapsed")

    if mode == "Favorite place":
        labels = [f"{item['city']}, {item['country']}" for item in favorites]
        selected_favorite_id = st.session_state.pop("selected_favorite_id", None)
        selected_index = 0
        if selected_favorite_id:
            for index, favorite in enumerate(favorites):
                if favorite["id"] == selected_favorite_id:
                    selected_index = index
                    break
        selected = st.sidebar.selectbox("Saved places", labels, index=selected_index)
        return favorite_to_location(favorites[labels.index(selected)])

    if mode == "Use Google Maps coordinates":
        lat = st.sidebar.number_input("Latitude", value=10.7769, format="%.6f")
        lon = st.sidebar.number_input("Longitude", value=106.7009, format="%.6f")
        if st.sidebar.button("Find city from coordinates", type="primary", use_container_width=True):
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
    with cols[0]:
        render_metric_card("Temperature", fmt_temp(main.get("temp"), units), weather_group.capitalize())
    with cols[1]:
        render_metric_card("Feels like", fmt_temp(main.get("feels_like"), units), "Human-perceived temperature")
    with cols[2]:
        render_metric_card("Humidity", f"{main.get('humidity', '--')}%", "Relative humidity")
    with cols[3]:
        render_metric_card("Wind", fmt_speed(wind.get("speed"), units), wind_direction(wind.get("deg")))
    with cols[4]:
        render_metric_card("Clouds", f"{clouds.get('all', '--')}%", "Cloud coverage")

    cols = st.columns(4)
    with cols[0]:
        render_metric_card("Pressure", f"{main.get('pressure', '--')} hPa", "Sea-level estimate")
    with cols[1]:
        render_metric_card("Visibility", f"{current.get('visibility', 0) / 1000:.1f} km", "Horizontal visibility")
    with cols[2]:
        render_metric_card("Sunrise", sunrise, "Local time")
    with cols[3]:
        render_metric_card("Sunset", sunset, "Local time")


def render_air_quality(air: dict) -> None:
    section("Air quality")
    item = (air.get("list") or [{}])[0]
    aqi = item.get("main", {}).get("aqi")
    label, css_class = AQI_LABELS.get(aqi, ("Unknown", "aqi-fair"))
    components = item.get("components", {})

    st.html(
        f"<div class='aqi-strip'>AQI score: <span class='{css_class}'>{aqi or '--'} - {escape(label)}</span></div>"
    )
    cols = st.columns(6)
    for col, key in zip(cols, ["co", "no2", "o3", "pm2_5", "pm10", "so2"]):
        with col:
            render_metric_card(key.upper().replace("_", "."), f"{components.get(key, 0):.2f}", "ug/m3")


def render_map(client: OpenWeatherClient, location: Location) -> None:
    section("Weather map")
    layer_names = st.multiselect(
        "Map layers",
        list(WEATHER_LAYERS.keys()),
        default=["Temperature", "Wind", "Clouds", "Precipitation"],
    )
    st.caption("Precipitation appears as blue map patches when OpenWeather has rain/snow data for the area.")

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


def render_save_current_city(location: Location) -> None:
    user = st.session_state.get("user")
    if not user:
        st.html(
            """
            <div class="save-place-bar">
                <div>
                    <strong>Want to keep this place?</strong>
                    <span>Open Profile to log in, then save favorite places.</span>
                </div>
            </div>
            """
        )
        return

    col_info, col_action = st.columns([3, 1])
    with col_info:
        st.html(
            f"""
            <div class="save-place-bar">
                <div>
                    <strong>Save this weather place</strong>
                    <span>{escape(location.label)} will be available from Dashboard and Profile.</span>
                </div>
            </div>
            """
        )
    with col_action:
        if st.button("Save current city", type="primary", use_container_width=True):
            storage.add_favorite(user["id"], location.name, location.country, location.lat, location.lon)
            st.success("City saved.")


def render_dashboard(api_key: str, units: str, lang: str) -> None:
    if not api_key.strip():
        render_empty_dashboard()
        st.info("Enter a valid OpenWeather API key in the sidebar to load live data.")
        return

    client = OpenWeatherClient(api_key, units, lang)
    location = resolve_location(api_key, units, lang)
    if not location:
        render_empty_dashboard()
        st.info("Choose a location from the sidebar to load weather data.")
        return

    st.session_state.selected_city = location.name
    try:
        current, forecast, air = get_weather_bundle(api_key, location.lat, location.lon, units, lang)
    except OpenWeatherError as exc:
        st.error(str(exc))
        st.info("Enter a valid OpenWeather API key in the sidebar to load live data.")
        st.stop()

    render_weather_scene(current, location, units)
    st.html(
        dedent(
            f"""
        <div class="location-strip">
            <strong>Current location:</strong> {escape(location.label)}
            <span>ISO 3166-1 alpha-2: {escape(location.country or '--')}</span>
            <span>Coordinates: {location.lat:.5f}, {location.lon:.5f}</span>
        </div>
        """
        )
    )
    render_save_current_city(location)
    render_current_weather(current, units)
    render_air_quality(air)
    render_map(client, location)
    render_forecast(forecast, units)


def login_signup_panel() -> None:
    tab_login, tab_signup = st.tabs(["Log in", "Sign up"])
    with tab_login:
        username = st.text_input("Username", key="login_user")
        password = st.text_input("Password", type="password", key="login_password")
        if st.button("Log in", type="primary", use_container_width=True):
            user = storage.authenticate(username, password)
            if user:
                st.session_state.user = dict(user)
                st.success("Logged in.")
                st.rerun()
            else:
                st.error("Invalid username or password.")

    with tab_signup:
        username = st.text_input("Username", key="signup_user")
        password = st.text_input("Password", type="password", key="signup_password")
        if st.button("Create account", type="primary", use_container_width=True):
            ok, message = storage.create_user(username, password)
            if ok:
                st.success(message)
            else:
                st.error(message)


def render_profile() -> None:
    st.html(
        dedent(
            """
        <div class="profile-hero">
            <h1>Profile</h1>
            <p>Manage account access, password security, and saved weather places.</p>
        </div>
        """
        )
    )

    user = st.session_state.get("user")
    if not user:
        section("Account access")
        login_signup_panel()
        return

    section("Account")
    col_user, col_out = st.columns([3, 1])
    with col_user:
        st.html(f"<div class='account-pill'>Signed in as <strong>{escape(user['username'])}</strong></div>")
    if col_out.button("Log out", use_container_width=True):
        st.session_state.pop("user", None)
        st.rerun()

    section("Change password")
    with st.form("change_password_form"):
        current_password = st.text_input("Current password", type="password")
        new_password = st.text_input("New password", type="password")
        confirm_password = st.text_input("Confirm new password", type="password")
        submitted = st.form_submit_button("Update password", type="primary", use_container_width=True)
        if submitted:
            if new_password != confirm_password:
                st.error("New passwords do not match.")
            else:
                ok, message = storage.change_password(user["id"], current_password, new_password)
                if ok:
                    st.success(message)
                else:
                    st.error(message)

    section("Favorite places")
    favorites = storage.list_favorites(user["id"])
    if not favorites:
        st.info("No favorite places yet. Save one from the Dashboard page.")
    else:
        for favorite in favorites:
            cols = st.columns([3, 2, 1, 1])
            cols[0].write(f"**{favorite['city']}, {favorite['country']}**")
            cols[1].caption(f"{favorite['lat']:.4f}, {favorite['lon']:.4f}")
            if cols[2].button("View", key=f"view_{favorite['id']}", use_container_width=True):
                st.session_state.navigate_to = "Dashboard"
                st.session_state.selected_favorite_id = favorite["id"]
                st.rerun()
            if cols[3].button("Delete", key=f"delete_{favorite['id']}", use_container_width=True):
                storage.delete_favorite(user["id"], favorite["id"])
                st.rerun()

    section("Danger zone")
    with st.form("delete_account_form"):
        confirm = st.text_input("Type DELETE to remove your account and all favorite places")
        submitted = st.form_submit_button("Delete account", use_container_width=True)
        if submitted:
            if confirm == "DELETE":
                storage.delete_user(user["id"])
                st.session_state.clear()
                st.success("Account deleted.")
                st.rerun()
            else:
                st.error("Confirmation text does not match.")


def sidebar_settings() -> tuple[str, str, str, str]:
    with st.sidebar:
        st.title("MyWeather")
        if "page_selector" not in st.session_state:
            st.session_state.page_selector = "Dashboard"
        if "navigate_to" in st.session_state:
            st.session_state.page_selector = st.session_state.pop("navigate_to")
        page = st.radio(
            "Page",
            ["Dashboard", "Profile"],
            key="page_selector",
        )
        st.divider()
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

        user = st.session_state.get("user")
        st.divider()
        if user:
            st.html(f"<div class='sidebar-status signed'>Signed in<br><strong>{escape(user['username'])}</strong></div>")
        else:
            st.html("<div class='sidebar-status'>Not signed in</div>")
    return page, api_key, units, lang


def main() -> None:
    storage.init_db()
    inject_css()
    page, api_key, units, lang = sidebar_settings()

    if page == "Profile":
        render_profile()
    else:
        render_dashboard(api_key, units, lang)


if __name__ == "__main__":
    main()
