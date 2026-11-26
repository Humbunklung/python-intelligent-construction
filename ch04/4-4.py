import numpy as np

class CylinderColumn():
    def __init__(self, radius, height):
        self.radius = radius
        self.height = height

    def volume(self):
        return np.pi * (self.radius ** 2) * self.height

    def surface_area(self):
        return 2 * np.pi * self.radius * (self.radius + self.height)

class PipeColumn(CylinderColumn):
    def __init__(self, radius, height, thickness):
        super().__init__(radius, height)
        self.thickness = thickness

    def volume(self):
        outer_volume = super().volume()
        inner_radius = self.radius - self.thickness
        inner_volume = np.pi * (inner_radius ** 2) * self.height
        return outer_volume - inner_volume

if __name__ == "__main__":
    pipe = PipeColumn(0.4, 4, 0.05)
    print("Volume:", pipe.volume())        