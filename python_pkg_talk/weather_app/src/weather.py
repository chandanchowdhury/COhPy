from weather_client import WeatherClient
from pprint import PrettyPrinter

# Convenient way of pretty printing objects of JSON
pp = PrettyPrinter(indent=2).pprint


client = WeatherClient()

def forecast():
    lat = 39.96
    lon = -83.0093
    resp_dict = client.get_forecast(
        lat=lat,
        lon=lon,
    )
    pp(resp_dict)


if __name__ == "__main__":
    forecast()