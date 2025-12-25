from Card import Card
from Deck import Deck
from Game import Game
from Hand import Hand

# Testing deck class
deck = Deck()
deck.shuffle()

# Testing hand class
hand = Hand()
hand.add_card(deck.deal(2))
# print(hand.cards[1], hand.cards[0])
hand.display()

# Testing card class
# card1 = Card("heart",{"rank": "K", "value" : 10})
# print(card1)

G = Game()
G.play()