import pydantic


class CreateTelegramUser(pydantic.BaseModel):
    telegram_id: int
    username: str | None
