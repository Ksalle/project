from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime


@dataclass
class TaskRequest:
    topic: str
    level: str
    variants_count: int
    constraints: List[str] = field(default_factory=list)
    function_name: str = "solve"


@dataclass
class TaskVariant:
    variant_id: int
    title: str
    description: str
    function_name: str
    input_format: str
    output_format: str


@dataclass
class GeneratedTestSet:
    variant_id: int
    framework: str
    file_name: str
    content: str


@dataclass
class Submission:
    student_id: str
    variant_id: int
    source_code: str
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())


@dataclass
class CheckResult:
    student_id: str
    variant_id: int
    passed: bool
    tests_total: int
    tests_passed: int
    output: str
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())