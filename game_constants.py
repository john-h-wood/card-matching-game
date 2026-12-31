from enum import StrEnum
from random import choice

CARD_NUMBERS: list[int] = list(range(0, 10))

NUM_CHANGE_CARDS: int = 2
NUM_4CHANGE_CARDS: int = 1
NUM_SWITCH_CARDS_PER_COLOUR: int = 1
NUM_SKIP_CARDS_PER_COLOUR: int = 1
NUM_2_CARDS_PER_COLOUR: int = 1

DECKS_PER_GAME: int = 40
HAND_SIZE: int = 7

STACK_ADDITIONS: bool = True
TWO_PLAYER_SWITCH_AS_SKIP: bool = True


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


def interpret_power(request: str) -> Power:
    # Random power
    if request.upper() == 'RAND':
        return choice(list(Power))

    # Selecting by full power name
    if request.lower() in Power:
        return Power(request.lower())

    raise ValueError(f'Could not interpret {request} as a power')


def interpret_colour(request: str) -> Colour:
    # Random colour
    if request.upper() == 'RAND':
        return get_random_colour()

    # Selecting colour by first letter
    for c in Colour:
        if request.upper() == c[:1].upper():
            return c

    # Selecting by full colour name
    if request.lower() in Colour:
        return Colour(request.lower())

    raise ValueError(f'Colour request {request} could not be interpreted')


def get_random_colour() -> Colour:
    return choice(list(Colour))


def get_colour_options() -> str:
    return ', '.join(c.title() for c in Colour)


def select_colour_for_change() -> Colour:
    while True:
        try:
            return interpret_colour(input(f'Change to which colour? ({get_colour_options()}) '))
        except ValueError as e:
            print(e)
