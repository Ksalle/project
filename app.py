from models import TaskRequest, Submission
from storage import ensure_dirs, save_task_variant, save_test_set
from task_generator import TaskGenerator
from test_generator import TestGenerator
from checker import SolutionChecker


def main():
    ensure_dirs()

    request = TaskRequest(
        topic="Обработка списков",
        level="средний",
        variants_count=3,
        constraints=[
            "Использовать Python",
            "Решение оформить в виде функции",
            "Проверить граничные случаи"
        ],
        function_name="max_adjacent_sum"
    )

    print("=== Генерация заданий ===")
    task_generator = TaskGenerator()
    variants = task_generator.generate_variants(request)

    for variant in variants:
        save_task_variant(variant)
        print(f"[Вариант {variant.variant_id}] {variant.title}")
        print(variant.description)
        print("-" * 60)

    print("=== Генерация тестов ===")
    test_generator = TestGenerator()
    for variant in variants:
        test_set = test_generator.generate_pytest_for_variant(variant)
        save_test_set(test_set)
        print(f"Тесты сохранены: {test_set.file_name}")

    print("=== Проверка решения ===")
    submission_code = '''
def max_adjacent_sum(data):
    if len(data) < 2:
        return None

    best = data + data
    for i in range(len(data) - 1):
        current = data[i] + data[i + 1]
        if current > best:
            best = current
    return best
'''.strip()

    submission = Submission(
        student_id="student_01",
        variant_id=1,
        source_code=submission_code
    )

    checker = SolutionChecker(working_dir=".")
    result = checker.check(submission)

    print("Результат проверки:")
    print(f"Пройдено тестов: {result.tests_passed}/{result.tests_total}")
    print(f"Статус: {'успешно' if result.passed else 'ошибка'}")
    print(result.output)


if __name__ == "__main__":
    main()