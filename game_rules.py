from card import Card

CARD_COLOURS: list[str] = ['red', 'blue', 'green', 'yellow']
CARD_POWERS: list[str] = ['+2', 'skip', 'switch']
CARD_NUMBERS: list[int] = list(range(0, 10))

NUM_CHANGE_CARDS: int = 2
NUM_4CHANGE_CARDS: int = 1
NUM_SWITCH_CARDS_PER_COLOUR: int = 1
NUM_SKIP_CARDS_PER_COLOUR: int = 1
NUM_2_CARDS_PER_COLOUR: int = 1

DECKS_PER_GAME: int = 1


def is_valid_next_card(current: Card, future: Card) -> bool:
    pass
