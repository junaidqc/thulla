from card import Card, SUITS, RANKS 
import random


class Deck:
    def __init__(self):
        self.cards = []
        self.create_deck()
    def create_deck(self):
        for suit in SUITS:
            for rank in RANKS:
                curr_card = Card(rank, suit)
                self.cards.append(curr_card)
    def shuffle_deck(self):
        random.shuffle(self.cards)
    def display_deck(self):
        for card in self.cards:
            print(f"{card.rank} of {card.suit}")
    def get_deck_size(self):
        return len(self.cards)
    def deal_card(self):

        if len(self.cards) == 0:
            return None

        return self.cards.pop()
    


