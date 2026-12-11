
#import the pygame library 
import json
import pygame 
import sys
import time
import os
from entitys import *
from entityEvents import * 

os.environ['SDL_VIDEO_WINDOW_POS'] = "%d,%d" % (0,0)

#start the pygame module 
pygame.init() 

#variables for screen size: 
screen_width=768
screen_height=1024



#color code constants 
GREEN = (0,255,0)
WHITE = (255,255,255)
RED = (255,0,0)
BLUE = (0,0,255)
BLACK = (0,0,0)


#create a screen with dimensions 
screen = pygame.display.set_mode((screen_width, screen_height)) 

#set the screen caption 
pygame.display.set_caption("Spaceship game") 
#fills the screen initially with black
screen.fill((0, 0, 0))

#other variable initializers (fonts, text, images, etc)
start = time.time()
tick_start = time.time()

entityList = []
bulletList = []
enemyList = []

player = Charicter([190,screen_height-110],False,[100,100],100,screen)
EnemyTest = Enemy([0,0],False,[100,100],100,screen,"basic",1)

#the clock will be used to regulate the frame rate 
clock = pygame.time.Clock() 

#variable to control the game loop 
keep_playing=True 
#Game Loop - needed to keep updating and redrawing the screen 
while keep_playing==True: 
  #iterates over the current list of events(checks for events)  
  for event in pygame.event.get(): 
    #will stop the game loop if escape is pressed (doesn't work in Codio)
    if event.type == pygame.QUIT: 
      keep_playing = False
  #vars in loop
  tick_end = time.time()



  #add your key press code here
  pressed = pygame.key.get_pressed()
  if pressed[pygame.K_UP]:
    end = time.time()
    if end - start >=1:
      playerCurrLocation = player.getLocation()
      TempCordx = playerCurrLocation[0]
      TempCordy = playerCurrLocation[1]
     #print(playerCurrLocation)
      bulletList.append(Bullet([TempCordx+45,TempCordy], False, [10,50], 25, 1,screen))
      #print(len(bulletList))
      start = time.time()
  if pressed[pygame.K_DOWN]:
    print(rigid_test(bulletList[0],enemyList[0]))

  if pressed[pygame.K_LEFT]:
    player.update_Location([-5,0])
  if pressed[pygame.K_RIGHT]:
    player.update_Location([5,0])


  #add your entity check here
  for entity in bulletList:
    currentEntityLocation = entity.getLocation()
    currentEntityDimentions = entity.getDimentions()
    if (currentEntityLocation[1] <= 0-currentEntityDimentions[1]) or (currentEntityLocation[1]>=screen_height):
      bulletList.remove(entity)
      #print("removed!")
  
  #timed checks
  if tick_end - tick_start >= 0.05:
    tick_start = time.time()
    newEnemy = desideIfSpawn(screen)
    if not newEnemy:
      pass
    else:
      #print("created")
      enemyList.append(newEnemy)
  
  #all items drawn to the screen go here

  player.desplay_object()
  
  for entity in bulletList:
    entity.desplay_object()
    #print(f"Shown: {entity} index: {bulletList.index(entity)} Cordinates: {entity.getLocation()} yes: {entity.__class__}")
    entity.update_Location()
  
  
  for entity in enemyList:
    entity.desplay_object()
    #print(f"Shown: {entity} index: Cordinates: {entity.getLocation()} yes: {entity.__class__}")
    entity.update_Location()
  #This function call updates the screen
  pygame.display.update()
  screen.fill(BLACK)
  
  #sets the frame rate
  clock.tick(60)

#quits the pygame module 
pygame.quit() 
quit()