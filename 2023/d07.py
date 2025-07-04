from collections import Counter
from typing import TypeAlias, Literal

# ===========================
# PART 1
# ===========================
Card: TypeAlias = Literal["A", "K", "Q", "J", "T", "9", "8", "7", "6", "5", "4", "3", "2"]
Hand: TypeAlias = tuple[Card, Card, Card, Card, Card]
order = ("A", "K", "Q", "J", "T", "9", "8", "7", "6", "5", "4", "3", "2")[::-1]


def value(hand: Hand) -> int:
    counter = Counter(hand)

    # Five of a kind
    if len(counter) == 1:
        return (7, *tuple(order.index(card) for card in hand))

    # Four of a kind
    if any(count == 4 for count in counter.values()):
        return (6, *tuple(order.index(card) for card in hand))

    # Full house
    if any(count == 3 for count in counter.values()) and len(counter) == 2:
        return (5, *tuple(order.index(card) for card in hand))

    # Three of a kind
    if any(count == 3 for count in counter.values()):
        return (4, *tuple(order.index(card) for card in hand))

    # Two pair
    if len([count for count in counter.values() if count == 2]) == 2:
        return (3, *tuple(order.index(card) for card in hand))

    # One pair
    if len([count for count in counter.values() if count == 2]) == 1:
        return (2, *tuple(order.index(card) for card in hand))

    # High card
    if len(counter) == 5:
        return (1, *tuple(order.index(card) for card in hand))


hands = [line.split() for line in open("input.txt").readlines()]
hands.sort(key=lambda hand_bid_pair: value(hand_bid_pair[0]))
print(sum((i + 1) * int(bid) for i, (_, bid) in enumerate(hands)))


# ===========================
# PART 2
# ===========================
order = ("A", "K", "Q", "J", "T", "9", "8", "7", "6", "5", "4", "3", "2", "J")[::-1]


def value(hand: Hand) -> int:
    counter = Counter(hand)

    # Five of a kind
    if len(counter) == 1 or (len(counter) == 2 and "J" in counter):
        return (7, *tuple(order.index(card) for card in hand))

    # Four of a kind
    if any(count == 4 for count in counter.values()) or (
        "J" in counter and any(counter["J"] + count == 4 for card, count in counter.items() if card != "J")
    ):
        return (6, *tuple(order.index(card) for card in hand))

    # Full house
    if any(count == 3 for count in counter.values()) and len(counter) == 2 or (len(counter) == 3 and "J" in counter):
        return (5, *tuple(order.index(card) for card in hand))

    # Three of a kind
    if any(count == 3 for count in counter.values()) or (
        "J" in counter and any(counter["J"] + count == 3 for card, count in counter.items() if card != "J")
    ):
        return (4, *tuple(order.index(card) for card in hand))

    # Two pair:
    if len([count for count in counter.values() if count == 2]) == 2 or (
        len([count for count in counter.values() if count == 2]) == 1 and "J" in counter
    ):
        return (3, *tuple(order.index(card) for card in hand))

    # One pair
    if len([count for count in counter.values() if count == 2]) == 1 or "J" in counter:
        return (2, *tuple(order.index(card) for card in hand))

    # High card
    if len(counter) == 5:
        return (1, *tuple(order.index(card) for card in hand))


hands = [line.split() for line in open("input.txt").readlines()]
hands.sort(key=lambda hand_bid_pair: value(hand_bid_pair[0]))
print(sum((i + 1) * int(bid) for i, (_, bid) in enumerate(hands)))
