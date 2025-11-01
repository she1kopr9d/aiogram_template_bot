# trade_service/memory.py
import os
import json
from datetime import datetime

# Путь к файлу истории
HISTORY_PATH = "portfolio/trade_history.json"


def record_trade(pair: str, analysis: str, decision: str):
    """
    Сохраняет одно решение в историю торгов.
    """
    os.makedirs(os.path.dirname(HISTORY_PATH), exist_ok=True)

    # Загружаем существующую историю
    if os.path.exists(HISTORY_PATH):
        with open(HISTORY_PATH, "r", encoding="utf-8") as f:
            try:
                history = json.load(f)
            except json.JSONDecodeError:
                history = []
    else:
        history = []

    # Добавляем новое решение
    history.append({
        "timestamp": datetime.now().isoformat(),
        "pair": pair,
        "decision": decision,
        "analysis": analysis
    })

    # Сохраняем обратно
    with open(HISTORY_PATH, "w", encoding="utf-8") as f:
        json.dump(history, f, ensure_ascii=False, indent=2)
