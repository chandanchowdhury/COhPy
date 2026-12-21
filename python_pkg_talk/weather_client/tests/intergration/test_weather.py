from pprint import PrettyPrinter
from httpx import HTTPStatusError

from weather_client import WeatherClient


# Convenient way of pretty printing objects of JSON
pp = PrettyPrinter(indent=2).pprint


client = WeatherClient()

def test_get_forecast():
    # GPS coordinate of Rush alley
    lat = 39.96
    lon = -83.0093
    resp_dict = client.get_forecast(
        lat=lat,
        lon=lon,
    )
    # should be in NY timezome
    assert resp_dict["timeZone"] == "America/New_York"

def test_get_forecast_fail():
    # GPS coordinate of Rush alley
    lat = 0.0
    lon = 0.0
    try:
        resp_dict = client.get_forecast(
            lat=lat,
            lon=lon,
        )
        pp(resp_dict)
    except HTTPStatusError as hse:
        assert hse.response.status_code == 404, "Should have received HTTP 404"

