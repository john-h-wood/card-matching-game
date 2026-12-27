from card import *
from random import shuffle
from game_rules import *


class Deck:

    def __init__(self) -> None:
        self.cards: list[Card] = []
        for i in range(DECKS_PER_GAME):
            self.populate_deck()

    def populate_deck(self) -> None:
        # Add colour cards (number and power cards)
        for colour in CARD_COLOURS:
            for number in CARD_NUMBERS:
                self.cards.append(NumberCard(colour, number))
            for i in range(NUM_SWITCH_CARDS_PER_COLOUR):
                self.cards.append(ColourPowerCard(colour, 'switch'))
            for i in range(NUM_SKIP_CARDS_PER_COLOUR):
                self.cards.append(ColourPowerCard(colour, 'skip'))
            for i in range(NUM_2_CARDS_PER_COLOUR):
                self.cards.append(ColourPowerCard(colour, '+2'))

        # Add change cards
        for i in range(NUM_CHANGE_CARDS):
            self.cards.append(ChangeColour(False, None))
        for i in range(NUM_4CHANGE_CARDS):
            self.cards.append(ChangeColour(True, None))

    def shuffle(self) -> None:
        shuffle(self.cards)
