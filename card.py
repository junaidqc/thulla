
RANKS = {
    1: "A", 2: "2", 3: "3",
    4: "4", 5: "5", 6: "6",
    7: "7", 8: "8", 9: "9",
    10: "10", 11: "J", 12: "Q",
    13: "K"
}

SUITS = ["Hearts", "Diamonds", "Clubs", "Spades"]

RED_SUITS = ["Hearts", "Diamonds"]
BLACK_SUITS = ["Clubs", "Spades"]


class Card:

    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit

    def get_rank(self):
        return self.rank

    def get_suit(self):
        return self.suit

    def get_rank_name(self):
        return RANKS[self.rank]

    def get_color(self):
        if self.suit in RED_SUITS:
            return "Red"
        else:
            return "Black"

    def is_same_suit(self, other_card):
        return self.suit == other_card.suit

    def display(self):
        print(self.get_rank_name(), "of", self.suit)
    def get_strength(self):
        if self.rank == 1:
            return 14

        return self.rank

    def __str__(self):
        return self.get_rank_name() + " of " + self.suit
