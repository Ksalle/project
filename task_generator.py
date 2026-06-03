import re
from typing import List
from openai import OpenAI
from config import OPENAI_API_KEY, MODEL_NAME
from models import TaskRequest, TaskVariant
from prompts import build_task_prompt


class TaskGenerator:
    def __init__(self):
        self.client = OpenAI(api_key=OPENAI_API_KEY)

    def generate_variants(self, request: TaskRequest) -> List[TaskVariant]:
        prompt = build_task_prompt(
            topic=request.topic,
            level=request.level,
            variants_count=request.variants_count,
            constraints=request.constraints,
            function_name=request.function_name
        )

        response = self.client.responses.create(
            model=MODEL_NAME,
            input=prompt
        )

        text = response.output_text
        return self._parse_variants(text, request.function_name)

    def _parse_variants(self, text: str, function_name: str) -> List[TaskVariant]:
        pattern = re.split(r"### VARIANT \d+", text)
        chunks = [chunk.strip() for chunk in pattern if chunk.strip()]
        variants = []

        for idx, chunk in enumerate(chunks, start=1):
            title = self._extract_field(chunk, "TITLE")
            description = self._extract_field(chunk, "DESCRIPTION")
            input_format = self._extract_field(chunk, "INPUT")
            output_format = self._extract_field(chunk, "OUTPUT")

            variants.append(
                TaskVariant(
                    variant_id=idx,
                    title=title,
                    description=description,
                    function_name=function_name,
                    input_format=input_format,
                    output_format=output_format
                )
            )
        return variants

    @staticmethod
    def _extract_field(text: str, field_name: str) -> str:
        match = re.search(rf"{field_name}:\s*(.*?)(?=\n[A-Z]+:|\Z)", text, re.S)
        return match.group(1).strip() if match else ""