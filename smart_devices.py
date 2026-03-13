from abc import ABC, abstractclassmethod

class SmartDevices(ABC):
    def __init__(self,switch,voltage,battery,change,color):
        self.switch=switch
        self.voltage=voltage
        self.color=color
        self.battery=battery
        self.change=change
    def get_voltage(self):
        return self.voltage
    def replace_battery(self):
        if self.voltage < self.battery:
            self.change=True
        else:
            self.change=False
    @abstractclassmethod
    def power_off():
        pass

class SmartDoor(SmartDevices):
    def __init__(self,switch,voltage,battery,change,color,predefined_password,predefined_face_id):
        super().__init__(switch,voltage,battery,change,color)
        self.predefined_password=predefined_password
        self.predefined_face_id=predefined_face_id
        self.open=True
    def check_password(self):
        password=input("Enter the password: ")
        if password==self.predefined_password:
          self.switch=True
        else:
          self.switch=False
    def verify_face_id(self):
        face_id=input("Show your face on the camera: ")
        if face_id==self.predefined_face_id:
            self.switch=True
            print("Door Unlocked")
        else:
            self.switch=False
            print("Door Closed")
    def get_power_usage():
        print("Power usage: 200W")
    def power_off(self):
        self.open=False

class SmartLights(SmartDevices):
    def __init__(self,switch,voltage,battery,change,color,max_brightness,current_brightness):
       super().__init__(switch,voltage,battery,change,color)
       self.max_brightness=max_brightness
       self.current_brightness=current_brightness
       self.on=True
    def get_brightness(self):
        brightness=int(input("Enter A Brightness level: "))
        if brightness<=self.max_brightness:
            self.current_brightness=brightness
        else:
            self.current_brightness=self.max_brightness
    def get_power_usage():
        print("Power usage: 10W")
    def power_off(self):
        self.on=False

class SmartFans(SmartDevices):
    def __init__(self,switch,voltage,battery,change,color,max_speed,actual_speed):
        super().__init__(switch,voltage,battery,change,color)
        self.max_speed=max_speed
        self.actual_speed=actual_speed
        self.on=True
    def check_speed(self):
        current_speed=int(input("Enter current speed: "))
        if current_speed<self.max_speed:
            self.actual_speed=current_speed
        else:
            self.actual_speed=self.max_speed
    def get_power_usage():
        print("Power usage: 40W")
    def power_off(self):
        self.on=False
    

door = SmartDoor(False, 5, 10, False, "black", 1234, "darsh")
print("Voltage:", door.get_voltage())
door.check_password()
print("Door switch status:", door.switch)
door.verify_face_id()
print("Door switch status:", door.switch)
light = SmartLights(True, 5, 10, False, "white", 100, 50)
light.get_brightness()
print("Current brightness:", light.current_brightness)
fan = SmartFans(True, 5, 10, False, "grey", 5, 2)
fan.check_speed()
print("Fan speed:", fan.actual_speed)
fan.replace_battery()
print("Battery needs replacement:", fan.change)