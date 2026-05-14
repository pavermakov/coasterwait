from fastapi import APIRouter, Request

from app.schemas.park import ParksResponse
from app.schemas.ride import ParkRidesResponse
from app.services.queue_times import QueueTimesService

router = APIRouter()


def _service(request: Request) -> QueueTimesService:
    return request.app.state.queue_times_service  # type: ignore[no-any-return]


@router.get("/parks", response_model=ParksResponse)
async def list_parks(request: Request) -> ParksResponse:
    return await _service(request).get_parks()


@router.get("/parks/{park_id}/rides", response_model=ParkRidesResponse)
async def park_rides(park_id: int, request: Request) -> ParkRidesResponse:
    return await _service(request).get_park_rides(park_id)
