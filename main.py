'''class car:
    def __init__(self ,passengers):
        self.passengers = passengers
    def hi_all(self):
        for p in self.passengers:
            p.hi()
    def football(self):
        for p in self.passengers:
            p.scream()
class Human:
    def __init__(self, name):
        self.name = name
    def hi(self):
        print('Hi, my name is', self.name)
    def scream(self):
        print('WE GO WATCH FOOTBALL')
h1 = Human('Dexter')
h2 =  Human('Max')
h3 = Human('Taras')

c = car([h1, h2, h3])
c.hi_all()
c.football()'''

class Game:
    def __init__(self, name):
        self.name = name
        self.energy = 100
        self.money =0
        self.IQ =100
    def study(self):
        print('I am study',self.name)
        self.energy -= 20
        self.IQ += 20
    def work(self):
        print('I am work',self.name)
        self.energy -= 30
        self.money += 100
    def sleep(self):
        print('I am study',self.name)
        self.energy += 100

h1 = Game('Max')
h2 = Game('Bob')
h3 = Game('Dexter')


h1.study()
print('IQ = ',h1.IQ)
print('Energy = ',h1.energy)
print('Money = ',h1.money)

h1.work()
print('IQ = ',h1.IQ)
print('Energy = ',h1.energy)
print('Money = ',h1.money)

h1.sleep()
print('IQ = ',h1.IQ)
print('Energy = ',h1.energy)
print('Money = ',h1.money)

h2.study()
print('IQ = ',h2.IQ)
print('Energy = ',h2.energy)
print('Money = ',h2.money)

h2.work()
print('IQ = ',h2.IQ)
print('Energy = ',h2.energy)
print('Money = ',h2.money)

h2.sleep()
print('IQ = ',h2.IQ)
print('Energy = ',h2.energy)
print('Money = ',h2.money)

h3.study()
print('IQ = ',h3.IQ)
print('Energy = ',h3.energy)
print('Money = ',h3.money)

h3.work()
print('IQ = ',h3.IQ)
print('Energy = ',h3.energy)
print('Money = ',h3.money)

h3.sleep()
print('IQ = ',h3.IQ)
print('Energy = ',h3.energy)
print('Money = ',h3.money)



