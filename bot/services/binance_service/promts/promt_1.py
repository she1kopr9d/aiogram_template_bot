def get_candle_data_to_string(
    candles: list,
) -> str:
    text: str = ""
    i = 1
    for candle in candles:
        text += f"{i}: open={candle[1]}, high={candle[2]}, low={candle[3]}, close={candle[4]}, volume={candle[5]}\n"
    return text


def promt_candle(
    candles: list,
) -> str:
    text = f"У тебя данные о {len(candles)} последних свечах BTC/USDT."
    text += """Проанализируй паттерн и предскажи направление следующей свечи (вверх или вниз).
Ответь в формате JSON {"direction": "...", "confidence": ...}

Свечи:\n
"""
    text += get_candle_data_to_string(candles)
    text += (
        "спрогнозируй направление следующей свечи (up/down/neutral)\n"
        "Формат ответа: JSON {“direction”: “up”, “confidence”: 0.78} "
        "а также пиши на какой цене закончилась последняя свеча, НЕ ПИШИ МНОГО, ТОЛЬКО ПО ДЕЛУ, ЧТО Я ПОПРОСИЛ!!"
        " ДАВАЙ ЛУЧШЕ ТЫ БУДЕШЬ ПРОСТО ПИСАТЬ, ЧТО БЫ ТЫ СДЕЛАЛ В ТАКОЙ СЛУЧАЙ НА СЛЕДУЮЩИЕ 5 минут"
    )
    return text


def promt_candle_2(
    candles: list,
) -> str:
    text = f"""
У тебя данные последних {len(candles)} свечей.
Для каждой свечи вычисли следующие агрегированные признаки:
- изменение цены за окно
- средний объём
- волатильность
- отношение тела к тени
Выведи результат в JSON массиве чисел (не текстом).

Данные:\n
"""
    text += get_candle_data_to_string(candles)
    return text


def promt_candle_3(
    candles: list,
) -> str:
    text = """
Я тебе сейчас выведу свечи по последним новостям, они по времени от 1 до n.
Твоя задача проанализировать тенденцию рынка и сделать вывод на следующие 
5 свечей, куда пойдет график.

Вот свечи:\n
"""
    text += get_candle_data_to_string(candles)
    text += """

Можешь пожалуйста вывести текст в формате
Выведи результат в JSON
{
    "last_price": цена_по_которой_закрылась_последняя_сделка,
    "move": up/down/hold,
    "predict_price": твое_предположение_сколько_будет_стоить,
}
!!! (((НЕ НУЖНО ПИСАТЬ БОЛЬШЕ НИЧЕГО, КРОМЕ ЭТОЙ СТРУКТУРЫ))) !!!
"""
    return text
