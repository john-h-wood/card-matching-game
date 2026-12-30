
from random import shuffle, randint

from card import Card, ChangeColour, ColourPowerCard, NumberCard
from game_rules import CARD_NUMBERS, DECKS_PER_GAME, NUM_2_CARDS_PER_COLOUR, \
    NUM_4CHANGE_CARDS, NUM_CHANGE_CARDS, NUM_SKIP_CARDS_PER_COLOUR, \
    NUM_SWITCH_CARDS_PER_COLOUR
from game_constants import Colour
from game_event import GameEvent, GameEventType


class Deck:

    def __init__(self) -> None:
        self.cards: list[Card] = []
        for i in range(DECKS_PER_GAME):
            self.populate_deck()

    def populate_deck(self) -> None:
        # Add colour cards (number and power cards)
        # TODO use Power enum for power arguments
        for colour in list(Colour):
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

    def shuffle(self) -> GameEvent:
        shuffle(self.cards)
        return GameEvent(GameEventType.SHUFFLE,
                         'Deck shuffled',
                         None,
                         None,
                         True)

    def take_top_card(self) -> Card:
        if len(self.cards) < 1:
            raise ValueError('No card available')
        return self.cards.pop(0)

    def take_top_cards(self, quantity: int) -> list[Card]:
        return [self.take_top_card() for _ in range(quantity)]

    def place_in_deck(self, card: Card) -> None:
        self.cards.insert(randint(0, len(self.cards) - 1), card)

    def show_top_cards(self, quantity: int) -> None:
        print(', '.join([str(self.cards[i]) for i in range(quantity)]))

