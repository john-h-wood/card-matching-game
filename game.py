from card import Card, ChangeColour, ColourPowerCard, NumberCard
from deck import Deck
from game_constants import HAND_SIZE, InvalidCardError, Power, STACK_ADDITIONS, \
    TWO_PLAYER_SWITCH_AS_SKIP
from game_rules import is_valid_next_card
from player import Player, check_win, has_possible_play
from game_event import GameEvent, GameEventType
from typing import Generator


class Game:
    def __init__(self, players: list[Player]) -> None:
        self.deck: Deck = Deck()
        self.players: list[Player] = players
        self.players_won: list[Player] = []
        self.played_cards_stack: list[Card] = []
        self.active_player: Player = players[0]
        self.running_addition: int = 0
        self.turns_taken: int = 0
        self.game_events: list[GameEvent] = []

    def deal_cards(self) -> GameEvent:
        for player in self.players:
            player.hand = self.deck.take_top_cards(HAND_SIZE)
        return GameEvent(GameEventType.CARDS_DEALT,
                         f'Cards dealt:\n{self.get_players_state()}',
                         'Cards dealt',
                         'Cards dealt',
                         self.active_player, False)

    def set_starting_card(self) -> GameEvent:
        # TODO what if no remaining number card in deck?
        top_card = self.deck.take_top_card()
        while not isinstance(top_card, NumberCard):
            self.deck.place_in_deck(top_card)
            top_card = self.deck.take_top_card()
        self.played_cards_stack.append(top_card)
        return GameEvent(GameEventType.STARTING_CARD,
                         f'Starting card set as {top_card}',
                         None,
                         None,
                         self.active_player, True)

    def pull_for_another_card(self, player: Player) -> GameEvent:
        taken_card = self.deck.take_top_card()
        player.hand.append(taken_card)
        return GameEvent(GameEventType.CARD_PULL,
                         f'{player} pulled another card: {taken_card}',
                         f'{player} pulled for another card',
                         f'You pulled for another card: {taken_card}',
                         self.active_player, False)

    def set_initial_state(self) -> list[GameEvent]:
        events: list[GameEvent] = [self.deck.shuffle(), self.deal_cards(), self.set_starting_card()]
        self.active_player = self.players[0]
        self.running_addition = 0
        return events

    def update_state(self) -> Generator[GameEvent, None, None]:
        if not self.can_be_updated():
            raise ValueError('State cannot be updated')

        if self.turns_taken == 0:
            self.turns_taken = 1
            for event in self.set_initial_state():
                yield event

        else:
            self.turns_taken += 1
            current_card = self.played_cards_stack[-1]

            if current_card.requires_pickup():
                yield self.pickup_cards(self.active_player, self.running_addition)

            skip_player = False
            if not has_possible_play(self.active_player, current_card):
                yield self.pull_for_another_card(self.active_player)

            if has_possible_play(self.active_player, current_card):
                chosen_card = self.active_player.chosen_play(current_card)
                yield self.play_card(self.active_player, chosen_card, current_card)

                # Action card activities
                if isinstance(chosen_card, ColourPowerCard) and chosen_card.power == Power.SKIP:
                    skip_player = True

                if isinstance(chosen_card, ColourPowerCard) and chosen_card.power == Power.SWITCH:
                    if len(self.players) == 2 and TWO_PLAYER_SWITCH_AS_SKIP:
                        skip_player = True
                    else:
                        yield self.switch_direction()

                if isinstance(chosen_card, ColourPowerCard) and chosen_card.power == Power.PLUS_TWO:
                    yield self.require_pickup(2, current_card)

                if isinstance(chosen_card, ChangeColour) and chosen_card.add_four:
                    yield self.require_pickup(4, current_card)

            # Check win
            player_won = check_win(self.active_player)
            if player_won:
                yield GameEvent(GameEventType.PLAYER_WIN,
                                f'{self.active_player} won',
                                f'{self.active_player} won!',
                                f'You won!',
                                self.active_player, False)

                # Update players
                self.update_players(skip_player, player_won)

    def require_pickup(self, quantity: int, current_card: Card) -> GameEvent:
        if STACK_ADDITIONS and current_card.requires_pickup():
            self.running_addition += quantity
        else:
            self.running_addition = quantity
        return GameEvent(GameEventType.REQUIRE_PICKUP,
                         f'Added {quantity} to',
                         f' {self.running_addition=}',
                         None,
                         self.active_player, False)

    def pickup_cards(self, player: Player, quantity: int) -> GameEvent:
        taken_cards = self.deck.take_top_cards(quantity)
        player.hand.extend(taken_cards)
        cards_desc = ', '.join([str(card) for card in taken_cards])
        quantifier = 'cards' if quantity > 1 else 'card'
        return GameEvent(GameEventType.CARD_PICKUP,
                         f'{player} picked up {quantity} {quantifier}: {cards_desc}',
                         f'{player} picked up {quantity} {quantifier}',
                         f'You picked up {quantity} {quantifier}: {cards_desc}',
                         self.active_player, False)

    def play_card(self, player: Player, card: Card, current_card: Card) -> GameEvent:
        if not is_valid_next_card(current_card, card):
            raise InvalidCardError(f'Invalid next card: {current_card} -> {card}')
        self.played_cards_stack.append(card)
        player.hand.remove(card)
        return GameEvent(GameEventType.CARD_PLAYED,
                         f'{player} played {card}',
                         f'{player} played {card}',
                         f'You played {card}',
                         self.active_player, False)

    def update_players(self, skip_player: bool, add_current_to_winners: bool) -> list[GameEvent]:
        events: list[GameEvent] = []
        current_index = self.players.index(self.active_player)
        player_count = len(self.players)
        if skip_player:
            current_index += 1
            skipped_player = self.players[current_index % player_count]
            events.append(GameEvent(GameEventType.PLAYER_SKIPPED,
                                    f'{skipped_player} skipped',
                                    None,
                                    None,
                                    self.active_player, False))
        previous_player = self.active_player
        self.active_player = self.players[(current_index + 1) % player_count]
        events.append(GameEvent(GameEventType.ACTIVE_PLAYER,
                                f'{self.active_player} set as active player',
                                f'It is {self.active_player}\'s turn to play',
                                f'It is your turn to play',
                                self.active_player, False))
        if add_current_to_winners:
            self.players.remove(previous_player)
            self.players_won.append(previous_player)
            events.append(GameEvent(GameEventType.PLAYER_MARKED_WON,
                                    f'{previous_player} added to won players list',
                                    None,
                                    None,
                                    self.active_player, False))

        return events

    def switch_direction(self) -> GameEvent:
        # TODO this doesn't work, at least for two players :(
        self.players = self.players[::-1]

        return GameEvent(GameEventType.SWITCH_DIRECTION,
                         f'Switched play direction: {self.players}',
                         f'Switched play direction',
                         f'Switched play direction',
                         self.active_player, False)

    def get_players_state(self) -> str:
        player_descs: list[str] = []
        for player in self.players + self.players_won:
            cards_desc = ', '.join([str(c) for c in player.hand])
            player_descs.append(f'    - {player}: {cards_desc}')
        return '\n'.join(player_descs)

    def play(self) -> Generator[GameEvent, None, None]:
        while self.can_be_updated():
            for event in self.update_state():
                yield event
        winners_in_order = ', '.join([str(player) for player in self.players_won])

        yield GameEvent(GameEventType.REPORT_WIN_ORDER,
                        f'Win order: {winners_in_order}',
                        None,
                        None,
                        self.active_player, True)

    def can_be_updated(self) -> bool:
        return len(self.players) > 1
