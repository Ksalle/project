import os
import subprocess
import json
from models import Submission, CheckResult
from config import TESTS_DIR
from storage import save_submission, save_result


class SolutionChecker:
    def __init__(self, working_dir: str):
        self.working_dir = working_dir

    def check(self, submission: Submission) -> CheckResult:
        submission_path = save_submission(submission)
        test_file = os.path.join(TESTS_DIR, f"test_variant_{submission.variant_id}.py")

        temp_solution_path = os.path.join(self.working_dir, "student_solution.py")
        with open(submission_path, "r", encoding="utf-8") as src:
            code = src.read()
        with open(temp_solution_path, "w", encoding="utf-8") as dst:
            dst.write(code)

        result = subprocess.run(
            ["pytest", test_file, "-q"],
            capture_output=True,
            text=True,
            cwd=self.working_dir
        )

        stdout = result.stdout + "\n" + result.stderr
        tests_total, tests_passed = self._parse_pytest_output(stdout)
        check_result = CheckResult(
            student_id=submission.student_id,
            variant_id=submission.variant_id,
            passed=(result.returncode == 0),
            tests_total=tests_total,
            tests_passed=tests_passed,
            output=stdout.strip()
        )
        save_result(check_result)
        return check_result

    @staticmethod
    def _parse_pytest_output(output: str):
        total = 0
        passed = 0

        for line in output.splitlines():
            line = line.strip()
            if " passed" in line:
                parts = line.split()
                for part in parts:
                    if part.isdigit():
                        passed = int(part)
                        total = passed
                        return total, passed
            if " failed" in line or " error" in line:
                nums = [int(token) for token in line.replace(",", "").split() if token.isdigit()]
                if nums:
                    total = sum(nums)
                    if "passed" in line:
                        passed = nums
        return total, passed