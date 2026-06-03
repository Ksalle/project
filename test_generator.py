from openai import OpenAI
from config import OPENAI_API_KEY, MODEL_NAME
from models import TaskVariant, GeneratedTestSet
from prompts import build_test_prompt


class TestGenerator:
    def __init__(self):
        self.client = OpenAI(api_key=OPENAI_API_KEY)

    def generate_pytest_for_variant(self, variant: TaskVariant) -> GeneratedTestSet:
        task_description = f"""
Заголовок: {variant.title}

Условие:
{variant.description}

Формат входных данных:
{variant.input_format}

Формат выходных данных:
{variant.output_format}
""".strip()

        prompt = build_test_prompt(
            task_description=task_description,
            function_name=variant.function_name
        )

        response = self.client.responses.create(
            model=MODEL_NAME,
            input=prompt
        )

        code = response.output_text.strip()

        if code.startswith("```"):
            code = self._strip_fences(code)

        return GeneratedTestSet(
            variant_id=variant.variant_id,
            framework="pytest",
            file_name=f"test_variant_{variant.variant_id}.py",
            content=code
        )

    @staticmethod
    def _strip_fences(text: str) -> str:
        lines = text.splitlines()
        if lines and lines.startswith("```"):
            lines = lines[1:]
        if lines and lines[-1].startswith("```"):
            lines = lines[:-1]
        return "\n".join(lines).strip()