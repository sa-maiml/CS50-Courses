class Bulb:
    def __init__(self, brand):
        self.brand = brand
        self.brightness = 0

    def brighten(self):
        if self.brightness == 100:
            print("Maximum brightness reached!")
        else:
            self.brightness += 10


my_bulb = Bulb("Philips")
my_bulb.brighten()
my_bulb.brighten()
my_bulb.brighten()


print(my_bulb.brightness)
