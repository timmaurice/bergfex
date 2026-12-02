"""Shared fixtures for the whole suite."""

from unittest.mock import patch

import pytest
from homeassistant.helpers.aiohttp_client import async_get_clientsession

import custom_components.bergfex.coordinator as bergfex_coordinator


@pytest.fixture(autouse=True)
def _no_shared_pages_between_tests():
    """The shared page caches are module state, and live for minutes to hours.

    A test that reads a region page must not be served the one an earlier test
    left behind - two tests of the same region would otherwise depend on the
    order they run in.
    """
    bergfex_coordinator._FORECAST_CACHE.clear()
    bergfex_coordinator._REGION_PAGE_CACHE.clear()
    yield
    bergfex_coordinator._FORECAST_CACHE.clear()
    bergfex_coordinator._REGION_PAGE_CACHE.clear()


@pytest.fixture
def bergfex_via_aioclient_mock(hass, aioclient_mock):
    """Route curl_cffi page fetches through aioclient_mock."""

    class _Response:
        def __init__(self, status, url, headers, body):
            self.status_code = status
            self.url = url
            self.headers = headers
            self.content = body
            self.text = body.decode("utf-8", errors="replace")

    class _AsyncSession:
        def __init__(self, **kwargs):
            pass

        async def __aenter__(self):
            return self

        async def __aexit__(self, *exc):
            return False

        async def get(self, url, **kwargs):
            session = async_get_clientsession(hass)
            async with session.get(url, allow_redirects=True) as response:
                return _Response(
                    response.status,
                    str(response.url),
                    response.headers,
                    await response.read(),
                )

    with patch("custom_components.bergfex.fetch.AsyncSession", _AsyncSession):
        yield
