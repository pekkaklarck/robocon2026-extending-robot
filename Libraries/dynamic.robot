*** Settings ***
Library        Dynamic.py

*** Test Cases ***
Dynamic library example
    Keyword
    Keyword with arguments    hello
    Keyword with arguments    hello    world
