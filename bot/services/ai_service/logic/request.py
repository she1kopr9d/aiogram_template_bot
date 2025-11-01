import rabbit
import services.ai_service.schemas.history_request


async def request_ai(
    history: services.ai_service.schemas.history_request.AIHistoryRequest,
    timeout: float = 600.0,
) -> services.ai_service.schemas.history_request.AIHistoryRequest:
    result: services.ai_service.schemas.history_request.AIResponse = (
        await rabbit.broker.rpc(
            data=history,
            queue_name="ai_service.history_request",
            response_mode=services.ai_service.schemas.history_request.AIResponse,
            timeout=timeout,
        )
    )
    if result.status == "ok":
        history.add_message(
            role=services.ai_service.schemas.history_request.Role.ASISTENT,
            content=result.content,
        )
        return history
    else:
        print(result.details)
        raise Exception()
