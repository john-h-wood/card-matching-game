from enum import StrEnum
from typing import Optional

from player import Player


class GameEventType(StrEnum):
    SHUFFLE = 'shuffle'
    CARDS_DEALT = 'cards dealt'
    STARTING_CARD = 'starting card'
    CARD_PULL = 'card pull'
    INITIAL_STATE = 'initial state'
    REQUIRE_PICKUP = 'require pickup'
    CARD_PICKUP = 'card pickup'
    CARD_PLAYED = 'card played'
    PLAYER_SKIPPED = 'player skipped'
    ACTIVE_PLAYER = 'active player'
    PLAYER_MARKED_WON = 'player marked won'
    SWITCH_DIRECTION = 'switch direction'
    PLAYER_WIN = 'player win'
    REPORT_WIN_ORDER = 'report win order'

    # TODO add one-card-remaining event


class GameEvent:
    def __init__(self, event_type: GameEventType, omniscient_msg: str, third_person_msg:
                 Optional[str], first_person_msg: Optional[str],
                 downwards_visible: Optional[bool] = False,
                 player: Optional[Player] = None) -> None:
        self.event_type: GameEventType = event_type
        self.omniscient_msg: str = omniscient_msg
        self.third_person_msg: Optional[str] = third_person_msg
        self.first_person_msg: Optional[str] = first_person_msg
        self.player: Optional[Player] = player

        if downwards_visible:
            self.third_person_msg = self.omniscient_msg
            self.first_person_msg = self.omniscient_msg
