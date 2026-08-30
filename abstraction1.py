from abc import ABC, abstractmethod

class SmartDevice(ABC):
    @abstractmethod
    def activate(self):
        pass

class SmartLight(SmartDevice):
    def activate(self):
        print("Light is turning on")

class SmartTV(SmartDevice):
    def activate(self):
        print("TV is turning on")

class SmartSpeaker(SmartDevice):
    def activate(self):
        print("Speaker is playing music")

devices = [SmartLight(), SmartTV(), SmartSpeaker()]

for device in devices:
    device.activate()