from pydantic import BaseModel


class Ride(BaseModel):
    id: int
    name: str
    land_id: int | None
    land_name: str | None
    is_open: bool
    wait_time: int
    last_updated: str


class RideSummary(BaseModel):
    rides_total: int
    rides_open: int
    rides_closed: int
    avg_wait_open: float | None
    max_wait: int
    last_updated: str


class ParkRidesResponse(BaseModel):
    park_id: int
    summary: RideSummary
    rides: list[Ride]
