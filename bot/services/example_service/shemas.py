import pydantic
import services.base_service.schemas.response


class OnceRequest(pydantic.BaseModel):
    message: str


class OnceResponse(services.base_service.schemas.response.DefaultResponse):
    answer: str | None
