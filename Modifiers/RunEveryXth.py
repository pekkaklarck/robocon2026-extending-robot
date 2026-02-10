from robot.api import SuiteVisitor, TestSuite


class RunEveryXth(SuiteVisitor):

    def __init__(self, x: int = 2, start: int = 0):
        self.x = x
        self.start = start

    def start_suite(self, suite: TestSuite):
        suite.tests = suite.tests[self.start::self.x]
