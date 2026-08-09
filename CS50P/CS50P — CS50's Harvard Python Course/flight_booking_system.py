class Flight:
    def __init__(self, origin, destination):
        self.origin = origin
        self.destination = destination

    def __str__(self):
        return f"Flight from {self.origin} to {self.destination}"

    @classmethod
    def from_string(cls, data_string):
        origin, destination = data_string.split("-")
        return cls(origin, destination)


class BusinessFlight(Flight):
    def __init__(self, origin, destination, price):
        super().__init__(origin, destination)
        self.price = price

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, price):
        if price < 500:
            raise ValueError("Business class cannot be cheaper than 500!")
        else:
            self._price = price


# Test:
f = Flight.from_string("NYC-PAR")
b = BusinessFlight("NYC", "PAR", 800)
b.price = 200
