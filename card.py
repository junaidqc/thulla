from constants import RANKS, SUIT_SYMBOLS, RED_SUITS


class Card:
    def __init__(self, rank, suit):
        if rank not in RANKS:
            raise ValueError("Rank must be between 1 and 13.")
        if suit not in SUIT_SYMBOLS:
            raise ValueError("Invalid card suit.")

        self.rank = rank
        self.suit = suit

    def get_rank(self):
        return self.rank

    def get_suit(self):
        return self.suit

    def get_rank_name(self):
        return RANKS[self.rank]

    def get_strength(self):
        if self.rank == 1:
            return 14
        return self.rank

    def get_color(self):
        if self.suit in RED_SUITS:
            return "Red"
        return "Black"

    def short_name(self):
        return f"{self.get_rank_name()}{SUIT_SYMBOLS[self.suit]}"

    def __str__(self):
        return f"{self.get_rank_name()} of {self.suit}"

    def __repr__(self):
        return str(self)

    def __eq__(self, other):
        if not isinstance(other, Card):
            return False
        return self.rank == other.rank and self.suit == other.suit

    def __hash__(self):
        return hash((self.rank, self.suit))
