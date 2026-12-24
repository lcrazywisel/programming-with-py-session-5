









import random
from data import tarot_cards
from utils import line

def draw_tarot_card():
    card = random.choice(tarot_cards)
    card_name = card[0]
    card_meaning = card[1]
    card_message = card[2]
    line()
    print("A SPECIAL GIFT FROM OUR RESTAURANT")
    print("YOUR COMPLIMENTARY TAROT CARD")
    line()
    print("CARD:", card_name)
    print()
    print("MEANING:", card_meaning)
    print()
    print("MESSAGE FOR YOU:")
    print(card_message)
    print()
    print(
        "For entertainment and "
        "personal reflection only."
    )
    line()