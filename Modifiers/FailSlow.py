import sys

from robot.api import SuiteVisitor, ExecutionResult
from robot.result import TestCase


class FailSlow(SuiteVisitor):

    def visit_test(self, test: TestCase):
        if test.elapsed_time.total_seconds() > 0.05:
            test.status = "FAIL"
            test.message = "Too slow!"


if __name__ == "__main__":
    try:
        path = sys.argv[1]
    except IndexError:
        sys.exit("Usage: FailSlow.py <path>")
    result = ExecutionResult(path)
    result.suite.visit(FailSlow())
    result.save()
