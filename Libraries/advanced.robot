*** Settings ***
Library         Advanced.py    initial

*** Test Cases ***
Library state
    Set state    new
    Set state    newer

Library state 2
    Set state    newest

Embedded arguments
    This is good example
    This is bad example
    This is ugly example
    Number of cats is    7
    Number of dogs is    1
    Number of horses is

Custom keyword name
    Hello!
    🤖

Restricting values with Literal
    Move    LEFT
    Move    up
    Move    south

Restricting values with enums
    Turn   LEFT
    Turn   right
    Turn   wrong

Custom argument conversion
    Workshop    10.2.2026
    Workshop    bad

Skipping
    Skip me
    Fail    This should not be executed!

Continuable failures
    Fail softly    first
    Fail softly    second
    Log    Hello!
    Fail softly    third
    Log   Hello, again!
