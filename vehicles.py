class Vehicle:
    def move(self):
        raise NotImplementedError("Subclasses must implement move()")

class Car(Vehicle):
    def move(self):
        print("[Car] Driving on the road...")

class Plane(Vehicle):
    def move(self):
        print("[Plane] Flying in the sky...")

class Boat(Vehicle):
    def move(self):
        print("[Boat] Sailing on the water...")

# Polymorphism in action
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()
