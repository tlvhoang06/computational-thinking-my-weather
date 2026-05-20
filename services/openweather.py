from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import requests


BASE_URL = "https://api.openweathermap.org"


class OpenWeatherError(RuntimeError):
    """Raised when OpenWeather returns an unusable response."""


@dataclass(frozen=True)
class Location:
    name: str
    country: str
    lat: float
    lon: float
    state: str | None = None

    @property
    def label(self) -> str:
        state_part = f", {self.state}" if self.state else ""
        return f"{self.name}{state_part}, {self.country}"


class OpenWeatherClient:
    def __init__(self, api_key: str, units: str = "metric", lang: str = "en") -> None:
        self.api_key = api_key.strip()
        self.units = units
        self.lang = lang

    def _get(self, path: str, params: dict[str, Any]) -> Any:
        if not self.api_key:
            raise OpenWeatherError("Please enter an OpenWeather API key.")

        merged = {"appid": self.api_key, **params}
        try:
            response = requests.get(f"{BASE_URL}{path}", params=merged, timeout=15)
            response.raise_for_status()
        except requests.HTTPError as exc:
            message = "Could not load data from OpenWeather."
            try:
                payload = response.json()
                message = payload.get("message", message)
            except Exception:
                pass
            raise OpenWeatherError(str(message).capitalize()) from exc
        except requests.RequestException as exc:
            raise OpenWeatherError("Could not connect to OpenWeather. Check your network and API key.") from exc

        return response.json()

    def geocode_city(self, city: str, limit: int = 5) -> list[Location]:
        data = self._get("/geo/1.0/direct", {"q": city, "limit": limit})
        return [
            Location(
                name=item.get("name", "Unknown"),
                country=item.get("country", ""),
                state=item.get("state"),
                lat=float(item["lat"]),
                lon=float(item["lon"]),
            )
            for item in data
        ]

    def reverse_geocode(self, lat: float, lon: float, limit: int = 5) -> list[Location]:
        data = self._get("/geo/1.0/reverse", {"lat": lat, "lon": lon, "limit": limit})
        return [
            Location(
                name=item.get("name", "Unknown"),
                country=item.get("country", ""),
                state=item.get("state"),
                lat=float(item["lat"]),
                lon=float(item["lon"]),
            )
            for item in data
        ]

    def current_weather(self, lat: float, lon: float) -> dict[str, Any]:
        return self._get(
            "/data/2.5/weather",
            {"lat": lat, "lon": lon, "units": self.units, "lang": self.lang},
        )

    def forecast(self, lat: float, lon: float) -> dict[str, Any]:
        return self._get(
            "/data/2.5/forecast",
            {"lat": lat, "lon": lon, "units": self.units, "lang": self.lang},
        )

    def air_pollution(self, lat: float, lon: float) -> dict[str, Any]:
        return self._get("/data/2.5/air_pollution", {"lat": lat, "lon": lon})

    def tile_url(self, layer: str) -> str:
        return f"https://tile.openweathermap.org/map/{layer}/{{z}}/{{x}}/{{y}}.png?appid={self.api_key}"
