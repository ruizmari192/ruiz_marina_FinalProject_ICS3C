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
FONT_COLOUR = (119, 110, 101)
LIGHT_TEXT_COLOR = (249, 246, 242)

FONT = pygame.font.SysFont("comicsans", 60,bold=True)
Move_vel = 20 #move velocity of 20 pixels per second

SCREEN_WINDOW = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("2048 game")

###Classes define blueprints for creating objects that involve data and behaviour (variables and movement: functions)
# -----------------------------------------------------------------------
# Define the class
# -----------------------------------------------------------------------

class Tile: #to define the tiles and sotre them with it's movement behaviour

    def __init__(self, value, row, column): #to establish the instances (the data/variables) of the class
        self.value = value #to convert the parameters into attributes (variables that hold data specific to each parameter: value, row, column...)
        self.column = column #to get the position (x position)
        self.row = row #to get the position to draw new tiles (y position)
        self.x = column * RECT_WIDTH #to get the exact x position 
        self.y = row * RECT_HEIGHT #to get the exact y position

         #colors in order for 2, 4, 8, 16, 32, 64, 128, 256
    TILE_COLOURS = [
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
and then you can access it's atributors(next step):
square.value #output = 2  (this is dot notation)
square.row #output = 1

another instance:
circle = Tile(value = "2", row = "2", column = "1")
circle.row #output = 2
    """
#Methods are functions defined inside a class. They define the actions and behaviour that instances of a class can perform
    def get_colour(self): #to get the color that the specific tile has to be drawn in based on it's value

        colour_index = int(math.log2(self.value)) -1 #to get the number of times you have to multiply 2 to get the tile's current value (el exponente)
        #i need to substract 1 because to get 2 we need an exponent of 1 and the colours list are indented (they start with zero)
        
        #to access thecolour
        colour = self.TILE_COLOURS[colour_index] #to access the correct colour related to the value of the tile
        #define a instance with a new atributor
        
        return colour

    def draw(self, window): #to be able to draw it with the correct colour we already have
        colour = self.get_colour
        
        pygame.draw.rect(window, colour, (self.x, self.y, RECT_WIDTH, RECT_HEIGHT)) #to create the shape to draw it

        #write the text (the number):
        text = FONT.render(str(self.value), 1,FONT_COLOUR) #specify a surface
        #put the surface into the screen
        window.blit(
            text, 
            (self.x + (RECT_WIDTH / 2 - text.get_width() / 2), 
             self.y + ())
        )
        pass

    def movement(self, delta): #to conntrol movement and speed
        pass
    def set_position(self): #to determine the position a tile is currently in
        pass
# -----------------------------------------------------------------------
# Access the atributors of the instance
# -----------------------------------------------------------------------

#if the instance is dog the atributors are the name and specie
#if the instance is the square it's atributors are the value, the row, column, etc.



# -----------------------------------------------------------------------
# Call the method of the instance (calling functions on a class instance)
# -----------------------------------------------------------------------
#e.g: square.get_colour() #output should be the colour of the square



# -----------------------------------------------------------------------
# Update the attributors of the instance
# -----------------------------------------------------------------------

#you can add more atributors later

#you can also change one instance's atributors (rewrite them)
#e.g: with the instance dog, you can change the name writing it again: dog.name = "Max" #before it was buddy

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
