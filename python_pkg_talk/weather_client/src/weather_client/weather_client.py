import logging
from pprint import PrettyPrinter

import httpx

logger = logging.getLogger(__name__)
logging.getLogger("hpack").setLevel(logging.WARNING)
logging.getLogger("httpcore").setLevel(logging.WARNING)
logging.getLogger("httpx").setLevel(logging.WARNING)

pp = PrettyPrinter(indent=2).pprint

_BASE_URL = "https://api.weather.gov"
_TIMEOUT = httpx.Timeout(10.0, connect=60.0)
_CONTENT_TYPE = "application/geo+json"
_HEADERS = {
    "Content-Type": _CONTENT_TYPE, 
    "Accept": _CONTENT_TYPE,
    "User-Agent": "(www.cohpy.org, chandanchowdhuryksu+cohpy@gmail.com)",
}

def _raise_on_4xx_5xx(response):
    response.raise_for_status()

class WeatherClient:
    def __init__(self):
        # self._etag: str | None = None
        self.client = httpx.Client(
            base_url=_BASE_URL,
            timeout=_TIMEOUT,
            http2=True, 
            headers=_HEADERS,
            event_hooks={'response': [_raise_on_4xx_5xx]},
        )

    def get_forecast(
        self,
        lat: str,
        lon: str,
    ) -> dict:
        api = f"/points/{lat},{lon}"
        response = self.client.get(api)
        resp_dict = response.json()
        return resp_dict["properties"]

    