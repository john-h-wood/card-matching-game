from typing import Optional
from game_constants import (CARD_NUMBERS, Colour, Power, interpret_colour, select_colour_for_change,
                            interpret_power)


class Card:
    def __str__(self) -> str:
        raise NotImplementedError()

    def __eq__(self, other: object) -> bool:
        raise NotImplementedError()

    def __repr__(self) -> str:
        raise NotImplementedError()

    def requires_pickup(self) -> bool:
        raise NotImplementedError()


class NumberCard(Card):
    def __init__(self, colour: Colour, number: int) -> None:
        super().__init__()
        self.colour: Colour = colour
        self.number: int = number

    def __str__(self) -> str:
        return str.title(self.colour) + ' ' + str(self.number)

    def __eq__(self, other: object) -> bool:
        return (isinstance(other, NumberCard) and (self.colour == other.colour) and
                (self.number == other.number))

    def __repr__(self) -> str:
        return str.upper(self.colour[:1]) + str(self.number)

    def requires_pickup(self) -> bool:
        return False


class ColourPowerCard(Card):
    def __init__(self, colour: Colour, power: Power) -> None:
        super().__init__()
        self.colour: Colour = colour
        self.power: Power = power

    def __str__(self) -> str:
        return str.title(self.colour) + ' ' + str.title(self.power)

    def __eq__(self, other: object) -> bool:
        return (isinstance(other, ColourPowerCard) and (self.colour == other.colour) and
                (self.power == other.power))

    def __repr__(self) -> str:
        return str.upper(self.colour[:1]) + self.power

    def requires_pickup(self) -> bool:
        return self.power == Power.PLUS_TWO


class ChangeColour(Card):
    def __init__(self, add_four: bool, next_colour: Optional[Colour]) -> None:
        super().__init__()
        self.add_four: bool = add_four
        self.next_colour: Optional[Colour] = next_colour

    def __str__(self) -> str:
        result = ['Change Colour',]
        if self.add_four:
            result.append('+4')
        if self.next_colour is not None:
            result.append(f'({self.next_colour})')
        return ' '.join(result)

    def __eq__(self, other: object) -> bool:
        return isinstance(other, ChangeColour) and (self.add_four == other.add_four)

    def __repr__(self) -> str:
        result = ['CC',]
        if self.add_four:
            result.append('+4')
        if self.next_colour is not None:
            result.append(f'({str.upper(self.next_colour[:1])})')
        return ' '.join(result)

    def requires_pickup(self) -> bool:
        return self.add_four


def interpret_card(request: str, allow_std_colour_input: bool = False) -> Card:
    args = request.split()
    max_recognizable_parts = 4
    for i in range(max_recognizable_parts - len(args)):
        args.append('')

    # change colour/cc (+4/4) (colour)
    if f'{args[0].lower()} {args[1].lower()}' == 'change colour' or args[0].lower() == 'cc':
        index_offset = 1 if args[0].lower() == 'change' else 0
        add_four = args[1 + index_offset] in ('4', '+4')
        colour_request = args[2 + index_offset] if add_four else args[1 + index_offset]
        if colour_request == '' and allow_std_colour_input:
            colour_request = select_colour_for_change()
        colour = interpret_colour(colour_request)
        return ChangeColour(add_four, colour)

    try:
        colour = interpret_colour(args[0])
        # Try as number card
        try:
            if args[1].startswith('+'):
                raise ValueError
            number = int(args[1])
            if number not in CARD_NUMBERS:
                raise ValueError
            return NumberCard(colour, number)
        except ValueError:
            # Try as power card
            power = interpret_power(args[1])
            return ColourPowerCard(colour, power)
    except ValueError:
        pass

    raise ValueError(f'Could not interpret {request} as a card')
