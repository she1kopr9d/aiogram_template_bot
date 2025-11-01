import pydantic
import enum
import typing
import services.base_service.schemas.response


class Role(str, enum.Enum):
    USER = "user"
    SYSTEM = "system"
    ASISTENT = "asistent"


class AIMessage(pydantic.BaseModel):
    role: Role
    content: str


class AIHistoryRequest(pydantic.BaseModel):
    history: typing.List[AIMessage] | None = None

    def add_message(
        self: "AIHistoryRequest",
        role: Role = Role.USER,
        content: str = "",
    ) -> None:
        if self.history is None:
            self.history = []
        self.history.append(AIMessage(
            role=role,
            content=content,
        ))

    def get_last_message(
        self: "AIHistoryRequest",
    ) -> AIMessage:
        return self.history[-1]


class AIResponse(
    services.base_service.schemas.response.DefaultResponse
):
    content: str | None
