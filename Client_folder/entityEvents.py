import json
import pygame 
import sys
import random
import time
import os
import math
import random
from entitys import *
def randomSpawn(screen):
    movementTypes = ["basic",]
    randomx = random.randint(100,924)
    
    enemy = Enemy([randomx,-100],False,[100,100],100,screen,"basic",1)
    return enemy