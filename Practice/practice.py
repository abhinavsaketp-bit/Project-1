from abc import ABC,abstractmethod

class SmartDevice(ABC):
    
    def show_device(self,name):
        print("What is your name: ",name)

    @abstractmethod
    def turn_on(self):
        pass 

class SmartLight(SmartDevice):

    def turn_on(self):
        print("Smart Device is ON")

class SmartFan(SmartDevice):

    def turn_on(self):
        print("Smart Fan is ON")

class SmartSpeaker(SmartDevice):

    def turn_on(self):
        print("Smart Speaker is ON")


Light=SmartLight()
Fan=SmartFan()
Speaker=SmartSpeaker()

Light.show_device("Living Room light")
Light.turn_on()

Fan.show_device("Living room fan")
Fan.turn_on()

Speaker.show_device("Theater Speakers")
Speaker.turn_on()

class SecurityCam:

    def check_status():
        print("Cam recording")

class DoorLock:

    def check_status():
        print("Door lock is locked")

Security=[SecurityCam(),DoorLock()]

for safe in Security:
    safe.check_status()







    


       
