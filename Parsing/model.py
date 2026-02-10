import sys
import astpretty
from robot.api import TestSuite
from robot.api.parsing import get_model, ModelVisitor, Tags, Token, KeywordCall

path = sys.argv[1]
model = get_model(path)
# astpretty.pprint(model)


class Fixer(ModelVisitor):

    def visit_Tags(self, node: Tags):
        for token in node.get_tokens(Token.ARGUMENT):
            if token.value == "bad":
                token.value = "good"

    def visit_KeywordCall(self, node: KeywordCall):
        kw = node.get_token(Token.KEYWORD)
        if kw.value == "Log to konsole":
            kw.value = "Log to console"


Fixer().visit(model)
model.save()

suite = TestSuite.from_model(model)
suite.run()
