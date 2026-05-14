from dataclasses import dataclass


@dataclass
class AppError(Exception):
    code: str
    message: str
    status_code: int


class UpstreamUnavailable(AppError):
    def __init__(self, message: str = "Queue-Times API is currently unreachable") -> None:
        super().__init__(
            code="upstream_unavailable",
            message=message,
            status_code=502,
        )


class UpstreamNotFound(AppError):
    def __init__(self, message: str = "Resource not found") -> None:
        super().__init__(
            code="not_found",
            message=message,
            status_code=404,
        )
