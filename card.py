from typing import Optional
from game_constants import Colour, Power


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
        return self.power == '+2'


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
