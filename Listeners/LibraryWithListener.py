from robot.api.deco import keyword, library


@library(scope="GLOBAL", listener="SELF")
class LibraryWithListener:

    def __init__(self):
        self.status = "initialized"

    def end_test(self, data, result):
        self.status = "reset"

    @keyword
    def set_status(self, status):
        print(f"Previous status: {self.status}")
        self.status = status
        print(f"New status: {self.status}")
