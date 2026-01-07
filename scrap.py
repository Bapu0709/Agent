class Animal:
    def __init__(self, name, version_number):
        self.name=name
        self.version_numer=version_number
        self.internal_tmep=24.0

    def say_hi(self):
        print("hello my name is"+self.name+"ready to help")

    def init_hardware(self):
        print("Init hardware")

    def print_info(self):
        self.say_hi()
        print("Version number:"+str(self.version_numer))
        print("temperature"+str(self.internal_tmep))

