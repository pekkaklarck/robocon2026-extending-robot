# Library API

In this directory we have examples related to creating libraries.

## Basic features

[basics.py](basics.py) and [basics.robot](basics.robot) cover the basics of
the library API. That includes creating a library as a module, creating keyword
as a function, logging, basics of argument conversion and reporting status.
Participants should be familiar with these topics beforehand, but we go through
them quickly before continuing with more advanced topics.

## Advanced topics

[advanced.robot](advanced.robot) and [Advanced.py](Advanced.py) were created
during the workshop day. They contain examples related to the following topics:

- Library state and passing arguments to libraries
- Advanced argument conversion (restricting values with `Enum` and `Literal`,
  custom converters, ...)
- `@keyword` and `@library` decorators
- Embedded arguments
- Skipping tests and continuable failures
- Generating documentation with [Libdoc](https://robotframework.org/robotframework/latest/RobotFrameworkUserGuide.html#library-documentation-tool-libdoc)

## Dynamic library API

[dynamic.robot](dynamic.robot) and [Dynamic.py](Dynamic.py) quickly introduces
the dynamic library API. This API is used, for example, by the
[Remote library API](https://github.com/robotframework/RemoteInterface) and
[PythonLibCore](https://github.com/robotframework/PythonLibCore) that in turn
is used by [SeleniumLibrary](https://github.com/robotframework/SeleniumLibrary)
and several other bigger libraries.

## More information

For more details about these features, and many more, see the
[Creating test libraries](http://robotframework.org/robotframework/latest/RobotFrameworkUserGuide.html#creating-test-libraries)
section in the *Robot Framework User Guide*.
