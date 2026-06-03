from models import TaskVariant
from test_generator import TestGenerator
from storage import ensure_dirs, save_test_set

def main():
    ensure_dirs()

    variant = TaskVariant(
        variant_id=1,
        title="Максимальная сумма соседних элементов",
        description="Реализовать функцию, которая принимает список целых чисел и возвращает максимальную сумму двух соседних элементов. Если список содержит менее двух элементов, вернуть None.",
        function_name="max_adjacent_sum",
        input_format="Список целых чисел.",
        output_format="Целое число или None."
    )

    generator = TestGenerator()
    test_set = generator.generate_pytest_for_variant(variant)
    save_test_set(test_set)

    print(test_set.content)


if __name__ == "__main__":
    main()