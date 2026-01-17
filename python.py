
class Character:
    def __init__(self, name, health, level):
        self.name = name
        self.health = health
        self.level = level

    def describe(self):
        print(f"Name: {self.name} | Health: {self.health} | Level: {self.level}")

    def takeDamage(self, amount):
        self.health -= amount

        if self.health < 0:
            self.health = 0

        print(f"{self.name} takes {amount} damage. Remaining health: {self.health}")




class Warrior(Character):
    allWarriors = []  

    def __init__(self, name, health=100, level=4):
        super().__init__(name, health, level)
        Warrior.allWarriors.append(self)

    def attack(self, target):
        if self.health <= 0:
            print(f"{self.name} cannot attack because they are defeated.")
            return

        if target.health <= 0:
            print(f"{target.name} is already defeated.")
            return

        if target is self:
            print("You cannot attack yourself!")
            return

        damage = self.level * 5
        print(f"{self.name} attacks {target.name} for {damage} damage!")

        target.takeDamage(damage)

        if target.health == 0:
            print(f"{target.name} has been defeated!")

    @staticmethod
    def listWarriors():
        print(f"{len(Warrior.allWarriors)} warriors available:")
        for warrior in Warrior.allWarriors:
            print(f"- {warrior.name} (Health: {warrior.health})")




class Healer(Character):
    def __init__(self, name, health=100, level=3):
        super().__init__(name, health, level)

    def heal(self, target):
        if target is self:
            print("Healers cannot heal themselves!")
            return

        if target.health == 0:
            print(f"{target.name} is dead and cannot be healed.")
            return

        if target.health >= 100:
            print(f"{target.name} is already at full health.")
            return

        heal_amount = self.level * 4
        target.health += heal_amount

        if target.health > 100:
            target.health = 100

        print(f"{self.name} heals {target.name} for {heal_amount} health!")



w1 = Warrior("Nawaf")
w2 = Warrior("Mujtaba")
h1 = Healer("Fadhel")
c1 = Character("Abdulrahman", 80, 2)

print("\n--- Battle Start ---\n")

w1.attack(c1)
w2.attack(c1)
h1.heal(c1)
w2.attack(h1)
h1.heal(h1)  

print("\n--- Warrior List ---\n")
Warrior.listWarriors()
