# 1. Parent Class: Superhero
class Superhero:
    """
    A class to represent a generic superhero.

    Attributes:
        name (str): The name of the superhero.
        power (str): The primary superpower.
        weakness (str): The superhero's vulnerability.
    """
    def __init__(self, name, power, weakness):
        """
        The constructor for the Superhero class.
        It initializes a new Superhero object with a unique name, power, and weakness.
        """
        print(f"Creating a new hero: {name}!")
        self.name = name
        self.power = power
        self.weakness = weakness

    def use_power(self):
        """A method to describe the hero using their primary power."""
        print(f"{self.name} unleashes their {self.power}!")

    def introduce(self):
        """A method for the hero to introduce themselves and their power."""
        print(f"I am {self.name}! My special power is {self.power}.")

# 2. Child Class (Inheritance): FlyingSuperhero
class FlyingSuperhero(Superhero):
    """
    A subclass of Superhero that adds flying capabilities.
    This demonstrates inheritance, as it gets all the attributes and methods
    from the Superhero class.
    """
    def __init__(self, name, power, weakness, flight_speed):
        """
        The constructor for FlyingSuperhero.
        It calls the parent class's __init__ method using super().
        This ensures the inherited attributes are also initialized.
        """
        # Call the constructor of the parent class (Superhero)
        super().__init__(name, power, weakness)
        # Add a new, unique attribute for this subclass
        self.flight_speed = flight_speed
        print(f"And they can fly at a speed of {self.flight_speed} mph!")

    def fly(self):
        """A new method specific to this flying subclass."""
        print(f"{self.name} soars through the sky at {self.flight_speed} mph!")

# --- Create instances of our classes ---
print("--- Activity 1: Superhero Class & Inheritance ---")
# Create a Superhero object
superhero_one = Superhero("Captain Courage", "super strength", "baking soda")
superhero_one.introduce()
superhero_one.use_power()
print("-" * 20)

# Create a FlyingSuperhero object, which inherits from Superhero
flying_hero = FlyingSuperhero("Sky Striker", "sonic flight", "a slow internet connection", 700)
flying_hero.introduce()  # This method is inherited from the parent class
flying_hero.use_power()  # This method is also inherited
flying_hero.fly()        # This is the new method from the child class
print("\n" + "=" * 50 + "\n")


# ==============================================================================
# Activity 2: Polymorphism Challenge
# This section demonstrates polymorphism, where different objects respond to
# the same method call in their own unique way.
# ==============================================================================

class Car:
    """A class to represent a car."""
    def move(self):
        """Define how a car moves."""
        print("Driving along the road")

class Plane:
    """A class to represent a plane."""
    def move(self):
        """Define how a plane moves."""
        print("Flying high in the sky")

class Boat:
    """A class to represent a boat."""
    def move(self):
        """Define how a boat moves."""
        print("Sailing across the water")

# --- Demonstrate polymorphism ---
print("--- Activity 2: Polymorphism Challenge ---")

# Create a list of different objects
vehicles = [Car(), Plane(), Boat()]

# Iterate through the list and call the same 'move()' method on each object.
# The method's behavior changes depending on the object's class.
for vehicle in vehicles:
    vehicle.move()