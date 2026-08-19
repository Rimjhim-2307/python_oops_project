class Device:
    def turn_on(self):
        print("Device turned on")


class Light(Device):
    def turn_on(self):
        print("Light turned on")


class Speaker(Device):
    def turn_on(self):
        print("Speaker started")


class SecurityCamera(Device):
    def __init__(self):
        self.__recording = False

    def turn_on(self):
        self.__recording = True
        print("Camera recording")


devices = [Light(), Speaker(), SecurityCamera()]

for device in devices:
    device.turn_on()