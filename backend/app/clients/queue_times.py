import time

import httpx
import tenacity

from app.core.exceptions import UpstreamNotFound, UpstreamUnavailable
from app.core.logging import get_logger

logger = get_logger(__name__)

_RETRY_TRANSIENT = (httpx.TimeoutException, httpx.ConnectError)


class QueueTimesClient:
    def __init__(self, http_client: httpx.AsyncClient, base_url: str) -> None:
        self._client = http_client
        self._base_url = base_url.rstrip("/")

    async def get_parks(self) -> bytes:
        return await self._fetch(f"{self._base_url}/parks.json")

    async def get_park_rides(self, park_id: int) -> bytes:
        return await self._fetch(f"{self._base_url}/parks/{park_id}/queue_times.json")

    async def _fetch(self, url: str) -> bytes:
        @tenacity.retry(
            retry=(
                tenacity.retry_if_exception_type(_RETRY_TRANSIENT)
                | tenacity.retry_if_result(lambda r: r.status_code >= 500)
            ),
            wait=tenacity.wait_exponential(multiplier=0.5, min=0.5, max=8),
            stop=tenacity.stop_after_attempt(3),
            reraise=True,
        )
        async def _do_fetch() -> httpx.Response:
            start = time.monotonic()
            try:
                response = await self._client.get(url)
            except _RETRY_TRANSIENT as exc:
                duration = time.monotonic() - start
                logger.warning(
                    "upstream_error", url=url, duration=round(duration, 3), error=str(exc)
                )
                raise
            duration = time.monotonic() - start
            logger.info(
                "upstream_call",
                url=url,
                status=response.status_code,
                duration=round(duration, 3),
            )
            return response

        try:
            response = await _do_fetch()
        except tenacity.RetryError as exc:
            raise UpstreamUnavailable() from exc
        except _RETRY_TRANSIENT as exc:
            raise UpstreamUnavailable() from exc

        if response.status_code == 404:
            raise UpstreamNotFound()
        if response.status_code >= 400:
            raise UpstreamUnavailable(f"Upstream returned {response.status_code}")
        if response.status_code >= 500:
            raise UpstreamUnavailable(f"Upstream returned {response.status_code} after retries")

        return response.content
