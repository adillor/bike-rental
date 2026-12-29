class Bike:
    def __init__(self, number, station, minutes):
        self._number = number
        self._station = station
        self._minutes = minutes

    def __str__(self):
        return f"Bike({self._number}, {self._station}, {self._minutes} мин)"
