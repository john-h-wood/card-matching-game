from tokenize import Number

from card import Card, ChangeColour, NumberCard, ColourPowerCard
from game_rules import CARD_COLOURS, is_valid_next_card
from random import choice


class Player:
    def __init__(self, name: str):
        self.name: str = name
        self.hand: list[Card] = []

    def __str__(self) -> str:
        return self.name

    def __repr__(self) -> str:
        return f'{self.name} ({', '.join([repr(card) for card in self.hand])})'

    def chosen_play(self, current_card: Card) -> Card:
        for card in self.hand:
            if is_valid_next_card(current_card, card):
                if isinstance(card, ChangeColour):
                    card.next_colour = choice(CARD_COLOURS)
                return card
        raise ValueError('No card can be played')


class PlayerRandomIntelligence(Player):
    def __init__(self, name: str):
        super().__init__(name)

    def chosen_play(self, current_card: Card) -> Card:
        valid_cards = []
        for card in self.hand:
            if is_valid_next_card(current_card, card):
                valid_cards.append(card)
        chosen_card = choice(valid_cards)
        if isinstance(chosen_card, ChangeColour):
            colour_counts = {'red': 0, 'blue': 0, 'green': 0, 'yellow': 0}
            for card in self.hand:
                if isinstance(card, NumberCard) or isinstance(card, ColourPowerCard):
                    colour_counts[card.colour] += 1
            max_colour = 'red'
            max_count = 0
            for colour in CARD_COLOURS:
                if colour_counts[colour] >= max_count:
                    max_colour = colour
                    max_count = colour_counts[colour]
            chosen_card.next_colour = max_colour

        return chosen_card


def has_possible_play(player: Player, current_card: Card) -> bool:
    for card in player.hand:
        if is_valid_next_card(current_card, card):
            return True
    return False


def check_win(player: Player) -> bool:
    return len(player.hand) == 0
