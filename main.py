from Card import Card
from Deck import Deck

deck = Deck()
deck.shuffle()
print(deck.cards)

card1 = Card("heart",{"rank": "K", "value" : 10})
print(card1)