
#import the pygame library 
import json
import pygame 
import sys
import random
import time
import os
import functions
os.environ['SDL_VIDEO_WINDOW_POS'] = "%d,%d" % (0,0)

#start the pygame module 
pygame.init() 

#variables for screen size: 
screen_width=690 
screen_height=290
movementy = 0
movementx = 0
score = 0
scores = []
dart =0
dart_x = []
dart_y = []



#color code constants 
GREEN = (0,255,0)
WHITE = (255,255,255)
RED = (255,0,0)
BLUE = (0,0,255)
BLACK = (0,0,0)

#other variable initializers (fonts, text, images, etc)


def load_text():
  print('lol')

#create a screen with dimensions 
screen = pygame.display.set_mode((screen_width, screen_height)) 

#set the screen caption 
pygame.display.set_caption("Dart game") 
#fills the screen initially with black
screen.fill((0, 0, 0))

emt = functions.Entity(9,9,9,9)

#the clock will be used to regulate the frame rate 
clock = pygame.time.Clock() 

#variable to control the game loop 
keep_playing=True 
y1 = 150
x1 = 150
timer = 0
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
    movementy -= 0.1
  if pressed[pygame.K_DOWN]:
    movementy += 0.1
  if pressed[pygame.K_LEFT]:
    movementx -= 0.1
  if pressed[pygame.K_RIGHT]:
    movementx += 0.1

  
  #add your player check here
 
    
  #all items drawn to the screen go here

  #This function call updates the screen
  pygame.display.update()
  screen.fill(BLACK)

  #sets the frame rate
  clock.tick(60)

#quits the pygame module 
pygame.quit() 
quit() 