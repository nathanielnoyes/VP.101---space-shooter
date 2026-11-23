
#import the pygame library 
import json
import pygame 
import sys
import random
import time
import os
from functions import *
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

#other variable initializers (fonts, text, images, etc)

entityList = []

player = Entity([190,screen_height-110],False,[100,100],100)


#create a screen with dimensions 
screen = pygame.display.set_mode((screen_width, screen_height)) 

#set the screen caption 
pygame.display.set_caption("Spaceship game") 
#fills the screen initially with black
screen.fill((0, 0, 0))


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

  #add your key press code here
  pressed = pygame.key.get_pressed()
  if pressed[pygame.K_UP]:
    print("fire")
  if pressed[pygame.K_DOWN]:
    print("ability")
  if pressed[pygame.K_LEFT]:
    player.setLocation([-5,0])
  if pressed[pygame.K_RIGHT]:
    player.setLocation([5,0])

  
  #add your player check here
  desplay_object(player,screen)
    
  #all items drawn to the screen go here

  #This function call updates the screen
  pygame.display.update()
  screen.fill(BLACK)

  #sets the frame rate
  clock.tick(60)

#quits the pygame module 
pygame.quit() 
quit() 