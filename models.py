from config import MIN_PRICE


class Bike:
    """Велосипедті жалдау туралы жазба."""

    def __init__(self, number, station, minutes):
        if not str(number).strip():
            raise ValueError("number бос болмауы керек")
        self._number = number
        self._station = station
        self._minutes = minutes

    def __str__(self):
        return f"Bike({self._number}, {self._station}, {self._minutes} мин)"

    def price(self):
        # 2 ₸/минут, бірақ ең аз төлем — MIN_PRICE
        return max(MIN_PRICE, self._minutes * 2)
