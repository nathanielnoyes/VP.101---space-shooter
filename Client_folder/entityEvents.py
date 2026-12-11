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
def rigid_test(entity1,entity2):
    
    
    
    
    
    
    
    '''location1 = entity1.getLocation()
    dimentions1 = entity1.getDimentions()
    bounding1 =  [[],[]]
    bounding1[0].append(location1)#point0,0
    bounding1[0].append([location1[0]+dimentions1[0],location1[1]])#point1,0
    bounding1[1].append([location1[0],location1[1]+dimentions1[1]])#point0,1
    bounding1[1].append([location1[0]+dimentions1[0],location1[1]+dimentions1[1]])#point1,1
    print(bounding1)
    location2 = entity2.getLocation()
    dimentions2 = entity2.getDimentions()
    bounding2 =  [[],[]]
    bounding2[0].append(location2)#point0,0
    bounding2[0].append([location2[0]+dimentions2[0],location2[1]])#point1,0
    bounding2[1].append([location2[0],location2[1]+dimentions2[1]])#point0,1
    bounding2[1].append([location2[0]+dimentions2[0],location2[1]+dimentions2[1]])#point1,1
    print(bounding2)
    if location1[0]'''