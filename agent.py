import ollama
from tools import TOOLS_SCHEMA, AVAILABLE_FUNCTIONS


def run_agent(question: str) -> str:
    """
    Отправляет вопрос модели вместе со списком доступных инструментов.
    Если модель хочет вызвать функцию — вызывает её и отдаёт результат обратно модели.
    Возвращает финальный текстовый ответ.
    """
    messages = [{"role": "user", "content": question}]

    # Первый запрос к модели — с описанием доступных инструментов
    response = ollama.chat(
        model="llama3.2",
        messages=messages,
        tools=TOOLS_SCHEMA,
    )

    response_message = response["message"]

    # Проверяем, попросила ли модель вызвать какую-то функцию
    if response_message.get("tool_calls"):
        # Добавляем "решение" модели в историю сообщений
        messages.append(response_message)

        for tool_call in response_message["tool_calls"]:
            function_name = tool_call["function"]["name"]
            function_args = tool_call["function"]["arguments"]

            print(f"=== Модель вызывает: {function_name}({function_args}) ===")

            function_to_call = AVAILABLE_FUNCTIONS.get(function_name)
            if function_to_call is None:
                result = f"Ошибка: функция {function_name} не найдена"
            else:
                result = function_to_call(**function_args)

            # Кладём результат выполнения функции обратно в историю сообщений
            messages.append({
                "role": "tool",
                "content": str(result),
            })

        # Второй запрос к модели — уже с результатом функции, чтобы получить финальный текстовый ответ
        final_response = ollama.chat(
            model="llama3.2",
            messages=messages,
        )
        return final_response["message"]["content"]

    # Если модель не захотела вызывать функцию — просто возвращаем её текстовый ответ
    return response_message["content"]

if __name__ == "__main__":
    print(run_agent("Сколько будет 15 умножить на 4?"))
    print("---")
    print(run_agent("Какая погода в Хельсинки?"))
