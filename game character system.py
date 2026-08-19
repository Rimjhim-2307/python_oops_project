class Character:
    def __init__(self,name,health):
        self.name = name
        self.health = health
    
    def attack(self):
        print(self.name,"attacks")
    
class Warrior(Character):
    def attack(self):
        print(self.name,"attack with sword")
        
class Mage(Character):
    def attack(self):
        print(self.name,"attack with magic")
        
class Archer(Character):
    def attack(self):
        print(self.name,"attack with arrow")
        
characters=[
    Warrior("Thor",100),
    Mage("Harry",80),
    Archer("Robin",90)
]

for character in characters:
    print("Name:",character.name)
    print("Health:",character.health)
    character.attack()
    print()