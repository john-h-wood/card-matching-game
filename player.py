from card import Card, ChangeColour, NumberCard, ColourPowerCard, interpret_card
from game_rules import is_valid_next_card
from game_constants import (Colour, get_random_colour, InvalidCardError,
                            select_colour_for_change)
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
                    card.next_colour = get_random_colour()
                return card
        raise ValueError('No card can be played')

    def get_hand_card_by_equality(self, reference_card: Card) -> Card:
        for card in self.hand:
            if card == reference_card:
                return card
        raise ValueError('No such card found in hand')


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
            for colour in Colour:
                if colour_counts[colour] >= max_count:
                    max_colour = colour
                    max_count = colour_counts[colour]
            chosen_card.next_colour = Colour(max_colour)

        return chosen_card


class ConsolePlayer(Player):
    def __init__(self, name: str, auto_play_singles: bool):
        super().__init__(name)
        self.auto_play_singles: bool = auto_play_singles

    def chosen_play(self, current_card: Card) -> Card:
        print(user_friendly_repr(self, current_card))

        if self.auto_play_singles:
            valid_cards = valid_next_cards(self, current_card)
            if len(valid_cards) == 1:
                return prepare_card_for_play(valid_cards[0])

        while True:
            try:
                chosen_card = interpret_valid_player_card(input('Which card would you like to play? '),
                                                          self, current_card)
                if not is_valid_next_card(current_card, chosen_card):
                    raise InvalidCardError('Invalid card')
                return prepare_card_for_play(chosen_card)
            except (ValueError, IndexError) as e:
                print(f'Could not interpret or use card: {e}')
            except InvalidCardError:
                print(f'Invalid card selected.')


def prepare_card_for_play(card: Card) -> Card:
    if isinstance(card, ChangeColour):
        card.next_colour = select_colour_for_change()
    return card


def has_possible_play(player: Player, current_card: Card) -> bool:
    for card in player.hand:
        if is_valid_next_card(current_card, card):
            return True
    return False


def check_win(player: Player) -> bool:
    return len(player.hand) == 0


def interpret_valid_player_card(request: str, player: Player, current_card: Card) -> Card:
    if len(player.hand) == 0:
        raise ValueError('Player has no cards')

    # Select random valid card
    if request.upper() == 'R' or request.upper() == 'RAND':
        return choice(valid_next_cards(player, current_card))

    # Try Card class interpretation
    try:
        card = interpret_card(request, True)
        if card not in valid_next_cards(player, current_card):
            raise InvalidCardError
        return player.get_hand_card_by_equality(card)
    except ValueError, InvalidCardError:
        pass

    # Try indexing on player's cards
    try:
        idx = int(request)
        if idx < 0 or idx >= len(player.hand):
            raise IndexError
        if player.hand[idx] not in valid_next_cards(player, current_card):
            raise InvalidCardError
        return player.hand[idx]
    except ValueError, IndexError, InvalidCardError:
        pass

    raise ValueError(f'Could not interpret \'{request}\' as a valid card for the player')


def valid_next_cards(player: Player, current_card: Card) -> list[Card]:
    valid_cards: list[Card] = []
    for card in player.hand:
        if is_valid_next_card(current_card, card):
            valid_cards.append(card)
    return valid_cards


def user_friendly_repr(player: Player, current_card: Card) -> str:
    res = f'Current card: {current_card}\n'
    res += 'Your cards:\n'
    card_lines = []
    for i, card in enumerate(player.hand):
        card_line = f'{"* " if is_valid_next_card(current_card, card) else "  "}{i} {card}'
        card_lines.append(card_line)
    res += '\n'.join(card_lines)
    return res
