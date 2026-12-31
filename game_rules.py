from card import Card, ChangeColour, ColourPowerCard, NumberCard


def is_valid_next_card(current_card: Card, next_card: Card) -> bool:
    if isinstance(next_card, ChangeColour):
        return True

    if isinstance(next_card, ColourPowerCard):
        # Check current card either has same colour or power
        if isinstance(current_card, NumberCard):
            if current_card.colour == next_card.colour:
                return True
        if isinstance(current_card, ColourPowerCard):
            if current_card.colour == next_card.colour:
                return True
            if current_card.power == next_card.power:
                return True
        if isinstance(current_card, ChangeColour):
            if current_card.next_colour == next_card.colour:
                return True

    if isinstance(next_card, NumberCard):
        # Check current card either has same colour or number
        if isinstance(current_card, NumberCard):
            if current_card.colour == next_card.colour:
                return True
            if current_card.number == next_card.number:
                return True
        if isinstance(current_card, ColourPowerCard):
            if current_card.colour == next_card.colour:
                return True
        if isinstance(current_card, ChangeColour):
            if current_card.next_colour == next_card.colour:
                return True

    return False

