import pydantic


class DefaultResponse(pydantic.BaseModel):
    status: str
    details: str | None
