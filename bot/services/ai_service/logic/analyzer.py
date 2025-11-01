import os
import json
import services.ai_service.schemas.history_request
import services.ai_service.logic.request


def load_prompt():
    base_dir = os.path.dirname(__file__)
    path = os.path.join(base_dir, "prompts", "analyzer.txt")
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


async def analyze_market(df, pair="BTC/USDT", timeframe="1h"):
    """
    Отправляет анализ данных в нейросеть.
    Возвращает текстовый отчёт.
    """
    prompt_template = load_prompt()
    df_copy = df.tail(10).copy()
    df_copy["timestamp"] = df_copy["timestamp"].astype(str)
    last_data = df_copy.to_dict(orient="records")
    user_prompt = prompt_template.format(
        pair=pair,
        timeframe=timeframe,
        data=json.dumps(last_data, ensure_ascii=False),
    )
    print("🧠 Отправляю данные нейросети...")
    history = services.ai_service.schemas.history_request.AIHistoryRequest()
    history.add_message(
        role=services.ai_service.schemas.history_request.Role.SYSTEM,
        content="You are an experienced cryptanalyst.",
    )
    history.add_message(
        content=user_prompt,
    )
    history = await services.ai_service.logic.request.request_ai(history)

    answer = history.get_last_message().content
    print("✅ Ответ получен.")
    return answer
