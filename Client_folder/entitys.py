import pygame 
import math
class Entity():
    def __init__(self,location,sprite,dimentions,screen):
        self._location=location
        self._sprite=sprite
        self._dimentions = dimentions
        self._screen = screen
        self._body = pygame.Rect(location[0],location[1],dimentions[0],dimentions[1])
    def setLocation(self,location):
        self._location = location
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
    def update_Location(self,movement):
        self._body.mpve += movement[0]
        self._location[1] += movement[1]
    def desplay_object(self):
        loc = self._location
        if not(self._sprite):
            pygame.draw.rect(self._screen,(255,0,0),self._body)
        else:
            pygame.screen.blit(object.getSprite(),loc[0],loc[1])
    


class Charicter(Entity):
    def __init__(self,location,sprite,dimentions,health,screen):
        super().__init__(location, sprite, dimentions,screen)
        self._health = health
    def setHealth(self,health):
        self._health = health
    def getHealth(self):
        return(self._health)

    
class Enemy(Charicter):
    def __init__(self,location,sprite,dimentions,health,screen,movementType,dificulty):
        super().__init__(location,sprite,dimentions,health,screen)
        self._originalPosition = location[0]
        self._movementType = movementType
        self._dificulty = dificulty
    def setMovementType(self,movementType):
        self._movementType = movementType
    def getMovementType(self):
        return(self._movementType)
    def setdificulty(self,dificulty):
        self._dificulty = dificulty
    def getdificulty(self):
        return(self._dificulty)
    def basic_movement(self):
        diff = self._dificulty
        self._location[1] += (diff/4)
    def wave_movement(self):
        x = self._location[0]
        y = self._location[1]
        self._location[0] = (math.sin( ( ( 1/ (self._dificulty*30) ) *y ) ) *100) +self._originalPosition
        self._location[1] += self._dificulty/4
    def update_Location(self):
        if self._movementType == "wave":
            self.wave_movement()
        else:
            self.basic_movement()



class Bullet(Entity):
    def __init__(self, location, sprite, dimentions, damage, direction,screen):
        super().__init__(location, sprite, dimentions,screen)
        self._direction = direction
        self._damage = damage
    def setDirection(self,direction):
        self._direction = direction
    def getdirection(self):
        return(self._direction)
    
    def setDamage(self,damage):
        self._damage = damage
    def getDamage(self):
        return(self._damage)
    def update_Location(self):
        speed = 10*self._direction
        y = self._location[0]
        x = self._location[1]
        self._location[1] -= speed
    def getLocation(self):
        return(self._location)