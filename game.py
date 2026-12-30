from typing import Optional
from card import Card, ChangeColour, ColourPowerCard, NumberCard
from deck import Deck
from game_constants import InvalidCardError, Power
from game_rules import HAND_SIZE, STACK_ADDITIONS, is_valid_next_card
from player import Player, check_win, has_possible_play


class Game:
    def __init__(self, players: list[Player], logging_path: Optional[str] = None):
        self.deck: Deck = Deck()
        self.players: list[Player] = players
        self.players_won: list[Player] = []
        self.played_cards_stack: list[Card] = []
        self.logging_path: Optional[str] = logging_path
        self.active_player: Player = players[0]
        self.running_addition: int = 0
        self.turns_taken: int = 0

        self.set_initial_state()

    def deal_cards(self) -> None:
        for player in self.players:
            player.hand = self.deck.take_top_cards(HAND_SIZE)

    def set_starting_card(self) -> None:
        # TODO what if no remaining number card in deck?
        top_card = self.deck.take_top_card()
        while not isinstance(top_card, NumberCard):
            self.deck.place_in_deck(top_card)
            top_card = self.deck.take_top_card()
        self.played_cards_stack.append(top_card)
        self.write_log(f'Starting card is {top_card}')

    def pull_for_another_card(self, player: Player, current_card: Card) -> bool:
        taken_card = self.deck.take_top_card()
        player.hand.append(taken_card)
        self.write_log(f'{player} pulled for another card: {taken_card}')
        return is_valid_next_card(current_card, taken_card)

    def set_initial_state(self) -> None:
        self.deck.shuffle()
        self.deal_cards()
        self.active_player = self.players[0]
        self.running_addition = 0
        self.turns_taken = 0
        self.set_starting_card()
        self.write_log('Initial game state set')
        self.write_log(self.get_players_state())

    def update_state(self) -> None:
        if len(self.players) == 0:
            raise ValueError('No active players.')

        self.turns_taken += 1
        current_card = self.played_cards_stack[-1]

        if current_card.requires_pickup():
            self.pickup_cards(self.active_player, self.running_addition)

        must_play = True
        skip_player = False
        if not has_possible_play(self.active_player, current_card):
            must_play = self.pull_for_another_card(self.active_player, current_card)

        if must_play:
            chosen_card = self.active_player.chosen_play(current_card)
            self.play_card(self.active_player, chosen_card, current_card)

            # Action card activities
            if isinstance(chosen_card, ColourPowerCard) and chosen_card.power == Power.SKIP:
                skip_player = True

            if isinstance(chosen_card, ColourPowerCard) and chosen_card.power == Power.SWITCH:
                self.switch_direction()

            if isinstance(chosen_card, ColourPowerCard) and chosen_card.power == Power.PLUS_TWO:
                self.require_pickup(2, current_card)

            if isinstance(chosen_card, ChangeColour) and chosen_card.add_four:
                self.require_pickup(4, current_card)

        # Check win
        player_won = check_win(self.active_player)
        if player_won:
            self.write_log(f'{self.active_player} has won')

        # Update players
        self.update_players(skip_player, player_won)

        self.write_log(self.get_players_state())

    def require_pickup(self, quantity: int, current_card: Card) -> None:
        if STACK_ADDITIONS and current_card.requires_pickup():
            self.running_addition += quantity
        else:
            self.running_addition = quantity

    def pickup_cards(self, player: Player, quantity: int) -> None:
        taken_cards = self.deck.take_top_cards(quantity)
        player.hand.extend(taken_cards)
        self.write_log(f'{player} picked up {quantity} cards: {[repr(c) for c in taken_cards]}')

    def play_card(self, player: Player, card: Card, current_card: Card) -> None:
        if not is_valid_next_card(current_card, card):
            raise InvalidCardError(f'Invalid next card: {current_card} -> {card}')
        self.played_cards_stack.append(card)
        player.hand.remove(card)
        self.write_log(f'** {player} played {card}')

    def update_players(self, skip_player: bool, add_current_to_winners: bool) -> None:
        current_index = self.players.index(self.active_player)
        player_count = len(self.players)
        if skip_player:
            current_index += 1
            self.write_log('Skipping player')
        previous_player = self.active_player
        self.active_player = self.players[(current_index + 1) % player_count]
        self.write_log(f'Active player set as {self.active_player}')
        if add_current_to_winners:
            self.players.remove(previous_player)
            self.players_won.append(previous_player)
            self.write_log(f'Added {previous_player} to winners')

    def switch_direction(self) -> None:
        # TODO this doesn't work, at least for two players :(
        self.players = self.players[::-1]
        self.write_log('Player order switched')

    def write_log(self, log: str) -> None:
        if self.logging_path:
            with open(self.logging_path, 'a') as file:
                file.write(log + '\n')

    def get_players_state(self) -> str:
        return ' | '.join([repr(player) for player in self.players])

    def play(self) -> None:
        while len(self.players) > 1:
            self.update_state()
        winners_in_order = ', '.join([str(player) for player in self.players_won])
        self.write_log(f'Completed game. Winners in order: {winners_in_order}')

