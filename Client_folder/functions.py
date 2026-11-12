
class Entity():
    def __init__(movement,location,shown,sprite):
        self._movement=movement
        self._location=location
        self._shown=shown
        self._sprite=sprite
    def setLocation(self):
        self.setLocation[0] += self.movement[0]
        self.setLocation[1] += self.movement[1]
        