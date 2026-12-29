from card import Card, ChangeColour, NumberCard, ColourPowerCard
from game_rules import CARD_COLOURS, is_valid_next_card, InvalidCardError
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


class ConsoleControlPlayer(Player):
    def __init__(self, name: str, auto_play_singles: bool):
        super().__init__(name)
        self.auto_play_singles: bool = auto_play_singles

    def user_friendly_repr(self, current_card: Card) -> str:
        res = 'Your cards:\n'
        card_lines = []
        for i, card in enumerate(self.hand):
            card_line = f'{"* " if is_valid_next_card(current_card, card) else "  "}{i} {card}'
            card_lines.append(card_line)
        res += '\n'.join(card_lines)
        return res

    def chosen_play(self, current_card: Card) -> Card:
        print(self.user_friendly_repr(current_card))

        if self.auto_play_singles:
            valid_cards = self.valid_next_cards(current_card)
            if len(valid_cards) == 1:
                return self.prepare_card_for_play(valid_cards[0])

        while True:
            try:
                chosen_card = self.interpret_card(input('Which card would you like to play? '),
                                                  current_card)
                if not is_valid_next_card(current_card, chosen_card):
                    raise InvalidCardError('Invalid card')
                return self.prepare_card_for_play(chosen_card)
            except (ValueError, IndexError) as e:
                print(f'Could not interpret or use card: {e}')
            except InvalidCardError:
                print(f'Invalid card selected.')

    def prepare_card_for_play(self, card: Card) -> Card:
        if isinstance(card, ChangeColour):
            card.next_colour = self.select_colour_for_change()
        return card

    def interpret_card(self, request: str, current_card: Card) -> Card:
        # If 'r', select random valid card
        if request.upper() == 'R':
            return choice(self.valid_next_cards(current_card))

        # If a number, assume it's an index on the hand
        try:
            idx = int(request)
            if idx < 0 or idx >= len(self.hand):
                raise IndexError('Not a valid index')
            return self.hand[idx]
        except ValueError:
            raise ValueError('Could not convert request to integer')
        # TODO add interpreter for card creation from string to card module. Check if a card in
        #  the hand

    def valid_next_cards(self, current_card: Card) -> list[Card]:
        valid_cards: list[Card] = []
        for card in self.hand:
            if is_valid_next_card(current_card, card):
                valid_cards.append(card)
        return valid_cards

    @staticmethod
    def select_colour_for_change() -> str:
        while True:
            colour = input(f'Change to which colour? {CARD_COLOURS} ')
            if colour.upper() == 'RAND':
                return choice(CARD_COLOURS)
            if str.upper(colour) == 'R':
                return 'red'
            if str.upper(colour) == 'B':
                return 'blue'
            if str.upper(colour) == 'Y':
                return 'yellow'
            if str.upper(colour) == 'G':
                return 'green'
            if str.lower(colour) in CARD_COLOURS:
                return str.lower(colour)
            print('Invalid card colour')


def has_possible_play(player: Player, current_card: Card) -> bool:
    for card in player.hand:
        if is_valid_next_card(current_card, card):
            return True
    return False


def check_win(player: Player) -> bool:
    return len(player.hand) == 0
