from time import sleep
from random import shuffle
from game import Game
from player import Player, ConsolePlayer, PlayerRandomIntelligence
from game_event import GameEvent, GameEventType as Get

IGNORE_EVENT_TYPES = (Get.SHUFFLE, Get.CARDS_DEALT, Get.INITIAL_STATE, Get.REQUIRE_PICKUP,
                      Get.PLAYER_MARKED_WON, Get.REPORT_WIN_ORDER)

print('Welcome to Console Card Matching! ===')
computer = PlayerRandomIntelligence('Computer')
human = ConsolePlayer(input('What is your name? '), False)

play_order: list[Player] = [human, computer]
shuffle(play_order)

human_first = play_order[0] == human

print(f'By random draw, {'you' if human_first else 'the computer'} will go first!\n')

card_game = Game(play_order)


def print_update_events(events: list[GameEvent]) -> None:
    for event in events:
        if event.event_type in IGNORE_EVENT_TYPES:
            continue
        if event.player == human:
            print(event.first_person_msg)
        else:
            print(event.third_person_msg)
        print()
        sleep(1.5)


while card_game.can_be_updated():
    new_events = card_game.update_state()
    print_update_events(new_events)
