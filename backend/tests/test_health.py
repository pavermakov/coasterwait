import httpx
import pytest


@pytest.mark.asyncio
async def test_health_returns_200(client: httpx.AsyncClient) -> None:
    response = await client.get("/v1/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
