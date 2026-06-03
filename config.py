import os

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
MODEL_NAME = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
GENERATED_DIR = os.path.join(BASE_DIR, "generated")
TASKS_DIR = os.path.join(GENERATED_DIR, "tasks")
TESTS_DIR = os.path.join(GENERATED_DIR, "tests")
SUBMISSIONS_DIR = os.path.join(GENERATED_DIR, "submissions")
RESULTS_DIR = os.path.join(GENERATED_DIR, "results")