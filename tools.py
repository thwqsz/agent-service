def calculate(expression: str) -> str:
    """Вычисляет математическое выражение и возвращает результат."""
    try:
        result = eval(expression)
        return str(result)
    except Exception as e:
        return f"Ошибка вычисления: {e}"


def get_weather(city: str) -> str:
    """Возвращает погоду в указанном городе (заглушка, без реального API)."""
    fake_weather_data = {
        "helsinki": "+15°C, облачно",
        "moscow": "+20°C, солнечно",
        "london": "+12°C, дождь",
    }
    city_key = city.lower()
    return fake_weather_data.get(city_key, f"Нет данных о погоде для города {city}")

TOOLS_SCHEMA = [
    {
        "type": "function",
        "function": {
            "name": "calculate",
            "description": "Вычисляет математическое выражение, например '2 + 2' или '15 * 4'",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "Математическое выражение для вычисления"
                    }
                },
                "required": ["expression"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Возвращает текущую погоду в указанном городе",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "Название города, например Helsinki или Moscow"
                    }
                },
                "required": ["city"]
            }
        }
    }
]

# Словарь для быстрого вызова функции по её имени (пригодится в agent.py)
AVAILABLE_FUNCTIONS = {
    "calculate": calculate,
    "get_weather": get_weather,
}