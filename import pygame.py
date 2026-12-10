import pygame
import random
import math

def draw_grid(window):
    for row in range(1, rows):
        y = row * RECT_HEIGHT 
        pygame.draw.line(window, OUTLINE_COLOR, (0, y), (SCREEN_WIDTH, y), outline_thickness)
    
    for col in range(1, columns):
        x = col * RECT_WIDTH
        pygame.draw.line(window, OUTLINE_COLOR, (x, 0), (x, SCREEN_HEIGHT), outline_thickness)

    pygame.draw.rect(window, OUTLINE_COLOR, (0, 0, SCREEN_WIDTH, SCREEN_HEIGHT), outline_thickness)
    
    pygame.display.flip()

def draw(window):
     window.fill(BACKGROUND_COLOR)

     draw_grid(window)

     pygame.display.flip()

pygame.init()


#frames per second, to set how quickly the game is and regulate the speed
FPS = 60

SCREEN_WIDTH = 600
SCREEN_HEIGHT = 600

rows = 3 #to create the 4 horizontal rows for the game
columns = 3 #to have 4 vertical rows

RECT_HEIGHT = SCREEN_HEIGHT // rows #to create the square's height 1/4 of the screen height 
RECT_WIDTH = SCREEN_WIDTH // columns #to create the square's width 1/4 of the screen width

#colors set up
OUTLINE_COLOR = (187, 173, 160) #to create the outline that recovers the screen
outline_thickness = 10
BACKGROUND_COLOR = (245, 245, 220)
FONT_COLOR = (119, 110, 101)
LIGHT_TEXT_COLOR = (249, 246, 242)

FONT = pygame.font.SysFont("comicsans", 60,bold=True)
Move_vel = 20 #move velocity of 20 pixels per second

SCREEN_WINDOW = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("2048 game")

###Classes define blueprints for creating objects that involve data and behaviour (variables and movement: functions)
# -----------------------------------------------------------------------
# Define the class
# -----------------------------------------------------------------------
class Tile:
# -----------------------------------------------------------------------
# Access the atributors of the instance
# Call the method of the instance
# Update the attributors of the instance
# -----------------------------------------------------------------------
    def __init__(self, value, row, column): #to establish the instances (the data/variables) of the class
        self.value = value #to convert the parameters into attributes (variables that hold data specific to each parameter: value, row, column...)
        self.row = row
        self.column = column
        self.x = column * RECT_WIDTH
        self.y = row * RECT_HEIGHT

         #colors in order for 2, 4, 8, 16, 32, 64, 128, 256
    TILE_COLORS = [
    (237, 229, 218),
    (238, 225, 201),
    (243, 178, 122),
    (246, 150, 101),
    (247, 124, 95),
    (247, 95, 95),
    (237, 208, 115),
    (237, 204, 99),
    (236, 202, 80),
]
# -----------------------------------------------------------------------
# Create an instance of the class
# -----------------------------------------------------------------------
    """
to create the instance you do this = 
square = Tile(value = "2", row = "1", column = "3")
and then you can name it:
square.value #output = 2  (this is dot notation)
square.row #output = 1

another instance:
circle = Tile(value = "2", row = "2", column = "1")
circle.row #output = 2
    """

    def get_color(self): #to get the color that the specific tile has to be drawn in based on it's value
        pass
    def draw(self, window): #to be able to draw it 
        pass
    
    
"""
def main(window): 
    pass

if __name__ == "__main__":
    main(SCREEN_WINDOW)
#to execute this function (main function) only if we are in the screen window
"""

#set up the game
running = True
clock = pygame.time.Clock()

while running:
    clock.tick(FPS)

    for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

    draw(SCREEN_WINDOW) #call the function that draws the window

""" 
#DRAWING:
  # Draw the background
    SCREEN_WINDOW.fill(BACKGROUND_COLOR)
    pygame.display.flip()
    #draw the grid
    pygame.draw.rect()
"""

pygame.quit()
