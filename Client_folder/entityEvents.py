import random
import random
from entitys import *
def randomSpawn(screen):
    movementTypes = ["wave",'basic']
    randomx = random.randint(100,668)
    ramdomMode = random.choice(movementTypes)
    enemy = Enemy([randomx,-100],False,[100,100],100,screen,ramdomMode,1)
    return enemy
def desideIfSpawn(screen):
    randomx = random.randint(0,150)
    
    if randomx == 10:
        return(randomSpawn(screen))
    return(False)