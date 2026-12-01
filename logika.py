import random
from ng_card import NG_Card


def create_cards():
    values = list("ABCDEFGH") * 2
    random.shuffle(values)

    return [NG_Card(value) for value in values]


def check_match(card1, card2):
    return card1.value == card2.value


def is_game_over(cards):
    return all(card.matched for card in cards)


def count_pairs(cards):
    return sum(card.matched for card in cards) // 2