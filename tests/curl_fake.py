"""Fake curl_cffi AsyncSession for the tests."""

from contextlib import contextmanager
from unittest.mock import patch


class CurlResponse:
    def __init__(self, status, *, body=b"", headers=None, url=""):
        self.status_code = status
        self.url = url
        self.headers = headers or {}
        self.content = body
        self.text = body.decode("utf-8", errors="replace")


class FakeCurl:
    def __init__(self, answer):
        self.answer = answer
        self.sessions = []
        self.gets = []

    def __call__(self, **kwargs):
        self.sessions.append(kwargs)
        return self

    async def __aenter__(self):
        return self

    async def __aexit__(self, *exc):
        return False

    async def get(self, url, **kwargs):
        self.gets.append((url, kwargs))
        return await self.answer(url, **kwargs)


@contextmanager
def patch_curl(answer):
    fake = FakeCurl(answer)
    with patch("custom_components.bergfex.fetch.AsyncSession", fake):
        yield fake


def patch_curl_from(session):
    """Serve curl requests from an aiohttp-style mock session."""

    async def answer(url, **kwargs):
        async with session.get(url, **kwargs) as response:
            if response.status == 200:
                body = (await response.text()).encode()
            else:
                try:
                    body = await response.content.read(1 << 20)
                except Exception:
                    body = b""
            # older mocks have no headers or url
            return CurlResponse(
                response.status,
                body=body,
                headers=getattr(response, "headers", None),
                url=str(getattr(response, "url", url)),
            )

    return patch_curl(answer)


@contextmanager
def patch_session(session):
    """Patch the coordinator's session and serve page fetches from it."""
    with patch(
        "custom_components.bergfex.coordinator.async_get_clientsession",
        return_value=session,
    ), patch_curl_from(session):
        yield
