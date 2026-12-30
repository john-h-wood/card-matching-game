"""
Play Uno against a mostly random computer, with some intelligence.
"""
from game import Game
from game_constants import InvalidCardError
from game_rules import is_valid_next_card
from player import PlayerRandomIntelligence, Player, ConsolePlayer
from random import shuffle
from card import Card

print('Welcome to Console UNO! ====')

name = input('Enter your name: ')
human = ConsolePlayer(name, False)
computer = PlayerRandomIntelligence('Computer')

player_order: list[Player] = [human, computer]
shuffle(player_order)
human_first = player_order[0] == human

print(f'By random draw, {"you" if human_first else "the Computer"} will start first!')

game = Game(player_order, None)


def print_computer_turn() -> None:
    c_cards = len(computer.hand)
    print()
    print(f'The Computer ({c_cards} {"card" if c_cards == 1 else "cards"} left) played: '
          f'{game.played_cards_stack[-1]}')


while len(game.players_won) == 0:
    game.update_state()
    if game.active_player == human:
        print_computer_turn()

human_won = game.players_won[0] == human
print(f'Game over. {"You" if human_won else "The Computer"} won!')


