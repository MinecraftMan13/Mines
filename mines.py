import pygame
import random


pygame.init()

screen = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("Made by Hackerpro13")

#Load the default font and set the size to 48
font = pygame.font.SysFont(None, 48)


stateofgame = None
text_surface = font.render(stateofgame, True, (255, 255, 255))



clock = pygame.time.Clock()

square_size = 300
gap = 5

# Total grid dimensions
grid_width = (square_size * 2) + gap
grid_height = (square_size * 2) + gap

# Top-left of the ENTIRE grid
start_x = (screen.get_width() - grid_width) / 2
start_y = (screen.get_height() - grid_height) / 2

positions = [
    (start_x, start_y),  # top left
    (start_x + square_size + gap, start_y),  # top right

    (start_x, start_y + square_size + gap),  # bottom left
    (start_x + square_size + gap,
     start_y + square_size + gap),  # bottom right
]



def reset_game():
    global IsBomb, lost_square, game_over, stateofgame, text_surface
    IsBomb = random.choice(positions)
    #print("The bomb is in square", positions.index(IsBomb) + 1)
    lost_square = None
    game_over = False
    stateofgame = ""
    text_surface = None


#Pick a random position for the bomb and print it to the console
lost_square = None
color = "white"
game_over = False
stateofgame = ""
text_surface = None
reset_game()

running = True

while running:

    #check if the x button is clicked
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN and game_over:
            reset_game()
        #Check if the mouse is clicked and get its position
        elif event.type == pygame.MOUSEBUTTONDOWN and not game_over:
            mouse_pos = pygame.mouse.get_pos()
            #Check if the mouse position is inside any of the squares
            for i, pos in enumerate(positions):
                rect = pygame.Rect(pos[0], pos[1], square_size, square_size)
                #If the mouse is inside the square, print which square was clicked and if it was the bomb or not
                if rect.collidepoint(mouse_pos):
                    #print(f"Square {i + 1} clicked at position {pos}")
                    #If its a bomb, print "You lost!" and change the color of the square to red, otherwise print "You won!" and change the color of the square to white
                    if i == positions.index(IsBomb):
                        #print("You lost!")
                        lost_square = i
                        game_over = True
                        stateofgame = "You lost! Press Enter to play again."
                        text_surface = font.render(stateofgame, True, (255, 255, 255))


    screen.fill((0, 0, 0))

    #Draw the squares
    for i, pos in enumerate(positions):
        rect = pygame.Rect(pos[0], pos[1], square_size, square_size)
        square_color = "red" if i == lost_square else "white"
        pygame.draw.rect(screen, square_color, rect)

    #Draw losing text if the player has lost
    if game_over and text_surface:
        text_x = max(20, int(start_x - text_surface.get_width() - 20))
        text_y = max(20, int(start_y - 50))
        screen.blit(text_surface, (text_x, text_y))

    #Draw to the screen
    pygame.display.flip()

    #FPS counter
    clock.tick(30)

pygame.quit()