*** Settings ***
Library        LibraryWithListener.py

*** Test Cases ***
Passing
    Log    Hello, world!
    Set status    new
    Set status    newer

Failing
    Set status    newest
    Fail    Something bad happened!

Passing again
    Log    Hello, again!
    Keyword

*** Keywords ***
Keyword
    Log    Hello, user keyword!
