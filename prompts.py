def build_task_prompt(topic: str, level: str, variants_count: int, constraints: list, function_name: str) -> str:
    constraints_text = "\n".join(f"- {item}" for item in constraints) if constraints else "- Без дополнительных ограничений"
    return f"""
Сгенерируй {variants_count} вариативных программных задания по Python.

Требования:
- Тема: {topic}
- Уровень сложности: {level}
- Имя функции в решении: {function_name}
- Все варианты должны быть эквивалентны по сложности.
- Каждый вариант должен содержать:
  1. Краткий заголовок
  2. Полное условие
  3. Формат входных данных
  4. Формат выходных данных

Дополнительные ограничения:
{constraints_text}

Верни результат в строгом формате:

### VARIANT 1
TITLE: ...
DESCRIPTION: ...
INPUT: ...
OUTPUT: ...

### VARIANT 2
...

Не добавляй лишних пояснений.
""".strip()


def build_test_prompt(task_description: str, function_name: str) -> str:
    return f"""
На основе следующего задания сгенерируй unit-тесты на pytest.

Требования:
- Имя функции решения: {function_name}
- Нужно покрыть обычные случаи, граничные случаи и некорректные/особые случаи, если они уместны.
- Верни только код файла test_*.py без markdown-ограждений.

Текст задания:
{task_description}
""".strip()