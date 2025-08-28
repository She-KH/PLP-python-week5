# Create a class representing anything you like (a Smartphone, Book, or even a Superhero!).
class Superhero:
    def __init__(self, name, origin, weakness):
        self.name = name
        self.origin = origin
        self.weakness = weakness
#Add attributes and methods to bring the class to life!
    def introduce(self):
        print(f"{self.name} from {self.origin} with weakness {self.weakness}")

    def act(self):
        print("This hero springs into action!")
#Use constructors to initialize each object with unique values.
#Add an inheritance layer to explore polymorphism or encapsulation.
# Subclass: Supergirl
class Supergirl(Superhero):
    def __init__(self):
        super().__init__(name="Supergirl", origin="Krypton", weakness="Kryptonite")

    def act(self):
        print("Supergirl flies into action with solar-powered strength!")

# Subclass: Superman
class Superman(Superhero):
    def __init__(self):
        super().__init__(name="Superman", origin="Krypton", weakness="Kryptonite")

    def act(self):
        print("Superman tears open his shirt and launches into flight!")

# Subclass: Green Lantern
class GreenLantern(Superhero):
    def __init__(self):
        super().__init__(name="Green Lantern", origin="Earth", weakness="Yellow energy")

    def act(self):
        print("Green Lantern activates his ring and forms a glowing construct!")

# Polymorphism Challenge! 🎭
heroes = [Supergirl(), Superman(), GreenLantern()]

# Loop through each hero and show their intro and action
for hero in heroes:
    hero.introduce()
    hero.act()
    print()

