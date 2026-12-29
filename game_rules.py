from card import Card, ChangeColour, ColourPowerCard, NumberCard

CARD_COLOURS: list[str] = ['red', 'blue', 'green', 'yellow']
CARD_POWERS: list[str] = ['+2', 'skip', 'switch']
CARD_NUMBERS: list[int] = list(range(0, 10))

NUM_CHANGE_CARDS: int = 2
NUM_4CHANGE_CARDS: int = 1
NUM_SWITCH_CARDS_PER_COLOUR: int = 1
NUM_SKIP_CARDS_PER_COLOUR: int = 1
NUM_2_CARDS_PER_COLOUR: int = 1

DECKS_PER_GAME: int = 40

HAND_SIZE: int = 7

STACK_ADDITIONS: bool = True


def is_valid_next_card(current_card: Card, next_card: Card) -> bool:
    if isinstance(next_card, ChangeColour):
        return True

    if isinstance(next_card, ColourPowerCard):
        # Check current card either has same colour or power
        if isinstance(current_card, NumberCard):
            if current_card.colour == next_card.colour:
                return True
        if isinstance(current_card, ColourPowerCard):
            if current_card.colour == next_card.colour:
                return True
            if current_card.power == next_card.power:
                return True
        if isinstance(current_card, ChangeColour):
            if current_card.next_colour == next_card.colour:
                return True

    if isinstance(next_card, NumberCard):
        # Check current card either has same colour or number
        if isinstance(current_card, NumberCard):
            if current_card.colour == next_card.colour:
                return True
            if current_card.number == next_card.number:
                return True
        if isinstance(current_card, ColourPowerCard):
            if current_card.colour == next_card.colour:
                return True
        if isinstance(current_card, ChangeColour):
            if current_card.next_colour == next_card.colour:
                return True

    return False


class InvalidCardError(Exception):
    pass


