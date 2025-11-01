import json
import os
from enum import Enum

import services.ai_service.schemas.history_request
import services.ai_service.logic.request


PORTFOLIO_PATH = "portfolio/portfolio.json"


class Mode(Enum):
    TEST = "test"
    REAL = "real"


def load_prompt():
    base_dir = os.path.dirname(__file__)
    path = os.path.join(base_dir, "prompts", "decision.txt")
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


class DecisionMaker:
    def __init__(self, mode: Mode = Mode.TEST):
        self.mode = mode
        self.portfolio = self.load_portfolio()

    def load_portfolio(self):
        """Loads the local test portfolio from JSON"""
        if not os.path.exists(PORTFOLIO_PATH):
            return {}
        with open(PORTFOLIO_PATH, "r") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return {}

    def save_portfolio(self):
        """Saves the current portfolio back to JSON"""
        os.makedirs(os.path.dirname(PORTFOLIO_PATH), exist_ok=True)
        with open(PORTFOLIO_PATH, "w") as f:
            json.dump(self.portfolio, f, indent=2)

    async def make_decision(self, analysis: str, pair: str = "BTC/USDT"):
        """
        Uses AI (via RPC) to decide: LONG, SHORT, CLOSE, or HOLD
        """
        prompt_template = load_prompt()
        user_prompt = prompt_template.format(analysis=analysis, pair=pair)

        print("🧠 Sending decision prompt to AI...")

        # создаем историю сообщений
        history = services.ai_service.schemas.history_request.AIHistoryRequest()
        history.add_message(
            role=services.ai_service.schemas.history_request.Role.SYSTEM,
            content="You are a crypto trading assistant that decides on actions based on analysis text.",
        )
        history.add_message(content=user_prompt)

        try:
            # запрос в AI через RPC
            history = await services.ai_service.logic.request.request_ai(history)
            action = history.get_last_message().content.strip().upper()
            print(f"✅ AI Decision received: {action}")
        except Exception as e:
            print(f"⚠️ Error in AI decision: {e}")
            action = "HOLD"

        # Тестовый режим — обновляем JSON портфель
        if self.mode == Mode.TEST:
            self.portfolio.setdefault(pair, {"position": None, "size": 0})

            if action in ["LONG", "SHORT"]:
                self.portfolio[pair]["position"] = action
                self.portfolio[pair]["size"] = 1
            elif action in ["CLOSE", "HOLD"]:
                self.portfolio[pair]["position"] = None
                self.portfolio[pair]["size"] = 0

            self.save_portfolio()
            print(f"💼 [TEST] {pair} -> {self.portfolio[pair]}")

        elif self.mode == Mode.REAL:
            print(f"💼 [REAL] Simulating trade: {pair} -> {action}")

        return action
