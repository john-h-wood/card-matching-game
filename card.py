from typing import Optional


class Card:
    def __str__(self) -> str:
        raise NotImplementedError()


class NumberCard(Card):
    def __init__(self, colour: str, number: int) -> None:
        super().__init__()
        self.colour = colour
        self.number = number

    def __str__(self) -> str:
        return str.title(self.colour) + ' ' + str(self.number)


class ColourPowerCard(Card):
    def __init__(self, colour: str, power: str) -> None:
        super().__init__()
        self.colour = colour
        self.power = power

    def __str__(self) -> str:
        return str.title(self.colour) + ' ' + str.title(self.power)


class ChangeColour(Card):
    def __init__(self, add_four: bool, next_colour: Optional[str]) -> None:
        super().__init__()
        self.add_four = add_four
        self.next_colour = next_colour

    def __str__(self) -> str:
        result = ['Change Colour',]
        if self.add_four:
            result.append('+4')
        if self.next_colour is not None:
            result.append(f'({self.next_colour})')
        return ' '.join(result)
