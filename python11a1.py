class dad:
    def __init__(self,eyes,aggressive):
        self.eyes = eyes
        self.aggressive = aggressive

    def display(self):
        print("Your eyes are", self.eyes)
        print("You are aggressive", self.aggressive)

#Child Class
class son(dad):
    def __init__(self,name,age, eyes, aggressive):
        self.name = name
        self.age = age

        #invoking th __init__ of the parent class

        dad.__init__(self,eyes,aggressive)

obj = son("Penguin",8,"blue",True)
obj.display()
