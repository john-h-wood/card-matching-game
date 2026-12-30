from enum import StrEnum
from random import choice


class InvalidCardError(Exception):
    pass


class Colour(StrEnum):
    RED = 'red'
    GREEN = 'green'
    BLUE = 'blue'
    YELLOW = 'yellow'


class Power(StrEnum):
    PLUS_TWO = '+2'
    SWITCH = 'switch'
    SKIP = 'skip'


def interpret_colour(request: str) -> Colour:
    # Random colour
    if request.upper() == 'RAND':
        return get_random_colour()

    # Selecting colour by first letter
    for c in Colour:
        if request.upper() == c[:1].upper():
            return c

    raise ValueError(f'Colour request {request} could not be interpreted')


def get_random_colour() -> Colour:
    return choice(list(Colour))


def get_colour_options() -> str:
    return ', '.join(c.title() for c in Colour)
