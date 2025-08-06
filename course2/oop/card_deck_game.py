import random


class Card:
    
    def __init__(self, suit, value):
        self.suit = suit
        self.value = value
        
    def __repr__(self):
        return f"{self.value} of {self.suit}"


class Deck:
    card_values = ("A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K")
    suits = ("Hearts", "Diamonds", "Clubs", "Spades")
    
    # def __init__(self):
    #     self.cards = []
    #     for card_value in Deck.card_values:
    #         suit = Deck.suits[random.randint(0, 3)]
    #         self.cards.append(Card(suit, card_value))
    
    def __init__(self):
        self.cards = [Card(suit, value) for suit in Deck.suits for value in Deck.card_values]
        
    def count(self):
        return len(self.cards)
    
    def __repr__(self):
        return f"Deck of {len(self.cards)} cards"
    
    def _deal(self, number):
        if not self.cards:
            raise ValueError("All cards have been dealt")

        dropped = self.cards[-number:]
        self.cards = self.cards[:-number]
        return dropped
        
    def shuffle(self):
        if self.count() < 52:
            raise ValueError("Only full decks can be shuffled")
        
        random.shuffle(self.cards)
        return self
            
    def deal_card(self):
        return self._deal(1)
    
    def deal_hand(self, number):
        return self._deal(number)

