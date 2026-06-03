import os
import json
from dataclasses import asdict
from config import TASKS_DIR, TESTS_DIR, SUBMISSIONS_DIR, RESULTS_DIR


def ensure_dirs():
    for path in [TASKS_DIR, TESTS_DIR, SUBMISSIONS_DIR, RESULTS_DIR]:
        os.makedirs(path, exist_ok=True)


def save_json(path: str, data: dict):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def load_json(path: str):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_task_variant(variant):
    path = os.path.join(TASKS_DIR, f"variant_{variant.variant_id}.json")
    save_json(path, asdict(variant))


def save_test_set(test_set):
    path = os.path.join(TESTS_DIR, test_set.file_name)
    with open(path, "w", encoding="utf-8") as f:
        f.write(test_set.content)


def save_submission(submission):
    path = os.path.join(
        SUBMISSIONS_DIR,
        f"student_{submission.student_id}_variant_{submission.variant_id}.py"
    )
    with open(path, "w", encoding="utf-8") as f:
        f.write(submission.source_code)
    return path


def save_result(result):
    path = os.path.join(
        RESULTS_DIR,
        f"result_student_{result.student_id}_variant_{result.variant_id}.json"
    )
    save_json(path, asdict(result))