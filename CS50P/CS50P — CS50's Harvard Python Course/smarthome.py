class Device:
    def __init__(self, brand, voltage):
        self.brand = brand
        self.voltage = voltage

    def __str__(self, device):
        return f"{device} {self.brand} with {self.voltage} V"

    @classmethod
    def from_string(cls, self):
        string = self.brand, self.voltage
        device_brand, voltage = string.split(",")
        device = cls(device)


class SmartLight(Device):
    def __init__(self, brand, voltage, brightness):
        super().__init__(brand, voltage)
        self.brightness = brightness

    def toggle(self):
        print("Adjusting the light...")

    @property
    def brightness(self):
        return self._brightness

    @brightness.setter
    def brightness(self, _brightness, toggle):
        if not 100 >= _brightness >= 0:
            raise ValueError("The brightness must be between 0 and 100!")
        else:
            toggle()
