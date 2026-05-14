from pydantic import BaseModel, field_validator


class ParkGroup(BaseModel):
    id: int
    name: str


class Park(BaseModel):
    id: int
    name: str
    country: str
    continent: str
    latitude: float
    longitude: float
    timezone: str
    group: ParkGroup

    @field_validator("latitude", "longitude", mode="before")
    @classmethod
    def coerce_float(cls, v: object) -> float:
        return float(v)  # type: ignore[arg-type]


class ParksResponse(BaseModel):
    parks: list[Park]
