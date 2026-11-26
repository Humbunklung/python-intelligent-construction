import numpy as np

class CylinderColumn():
    def __init__(self, radius, height):
        self.radius = radius
        self.height = height

    def volume(self):
        return np.pi * (self.radius ** 2) * self.height

    def surface_area(self):
        return 2 * np.pi * self.radius * (self.radius + self.height)

coll = CylinderColumn(3.0, 4.0)    
print("Volume:", coll.volume())
print("Surface Area:", coll.surface_area())