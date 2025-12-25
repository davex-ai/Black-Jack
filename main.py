import random
class Deck:
    def __init__(self):
        self.cards = []
        suits = ["spades","clubs","hearts", "diamonds"]
        ranks = [
                {"rank": "A", "value" : 11},
                {"rank": "2", "value" : 2},
                {"rank": "3", "value" : 3},
                {"rank": "4", "value" : 4},
                {"rank": "5", "value" : 5},
                {"rank": "6", "value" : 6},
                {"rank": "7", "value" : 7},
                {"rank": "8", "value" : 8},
                {"rank": "9", "value" : 9},
                {"rank": "10", "value" : 10},
                {"rank": "J", "value" : 10},
                {"rank": "Q", "value" : 10},
                {"rank": "K", "value" : 10},
            ]
        for suit in suits:
            for rank in ranks:
                self.cards.append([suit, rank])

    def shuffle(self):
        random.shuffle(self.cards)

    def deal(self, number):
        card_dealt = []
        for n in range(number):
            card_dealt.append(self.cards.pop())
            # card = cards.pop(number)
        return card_dealt
deck = Deck()
deck1 = Deck()
print(deck.cards )