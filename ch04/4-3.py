import numpy as np

class CylinderColumn:
    def __init__(self, radius, height):
        self.radius = radius
        self.height = height        

    def volume(self):
        return np.pi * (self.radius ** 2) * self.height

    def surface_area(self):
        return 2 * np.pi * self.radius * (self.radius + self.height)

    def material(self, density):
        self.desity = density

    def weight(self):
        return self.volume() * self.desity

if __name__ == "__main__":
    coll = CylinderColumn(3.0, 4.0)    
    coll.material(2500)
    print("Volume:", coll.volume())
    print("Surface Area:", coll.surface_area())
    print("Weight:", coll.weight())        