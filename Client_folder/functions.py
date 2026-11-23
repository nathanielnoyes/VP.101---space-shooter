
class Entity():
    def __init__(self,location,sprite,dimentions,health):
        self._location=location
        self._sprite=sprite
        self._dimentions = dimentions
        self._health = health
    def setLocation(self,movement):
        self._location[0] += movement[0]
        self._location[1] += movement[1]
    def getLocation(self):
        return(self._location)
    def setSprite(self,sprite):
        self._sprite=sprite
    def getSprite(self):
        return(self._sprite)
    def setDimentions(self,dimentions):
        self._dimentions = dimentions
    def getDimentions(self):
        return(self._dimentions)
    def setHealth(self,health):
        self._health = health
    def getHealth(self):
        return(self._health)