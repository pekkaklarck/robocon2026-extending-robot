import datetime
from enum import Enum, auto
from typing import Literal, Self

from robot.api.deco import keyword, library
from robot.api.exceptions import SkipExecution, ContinuableFailure


class TurnDirection(Enum):
    """Turn directions."""

    LEFT = auto()
    RIGHT = auto()


class EuroDate(datetime.date):

    @classmethod
    def convert(cls, value: str) -> Self:
        """Converts strings in format ``dd.mm.yyyy`` to date objects."""
        dt = datetime.datetime.strptime(value, "%d.%m.%Y")
        return EuroDate(dt.year, dt.month, dt.day)


@library(scope="GLOBAL", converters={EuroDate: EuroDate.convert})
class Advanced:
    """Example library."""

    def __init__(self, state="not set"):
        """Library can be initialized with optional state.

        The state can be altered using the `Set State` keyword.
        """
        self.state = state

    @keyword
    def set_state(self, state):
        """Sets new state.

        Also logs the previous one.
        """
        print(f"Previous state: {self.state}")
        self.state = state
        print(f"New state: {self.state}")

    @keyword("This is ${kind} example")
    def this_is_kind_example(self, kind):
        print(kind)

    @keyword("Number of ${animal} is")
    def number_of_animals_is(self, animal, count=0):
        print(animal, count)

    @keyword("Hello!", tags=["example", "tag"])
    def custom_name_1(self):
        pass

    @keyword("🤖", tags=["example"])
    def custom_name_2(self):
        pass

    @keyword
    def move(self, direction: Literal["LEFT", "RIGHT", "UP", "DOWN"]):
        print(f"Moving to {direction}")

    @keyword
    def turn(self, turn: TurnDirection):
        print(f"Turning {turn.name}")

    @keyword
    def workshop(self, date: EuroDate):
        print(date.year)

    @keyword
    def skip_me(self):
        raise SkipExecution("There should be a good reason for this...")

    @keyword
    def fail_softly(self, message: str):
        raise ContinuableFailure(message)
