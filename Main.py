import pygame

pygame.init()
# Sets the GUI screen width and height
Screen_Width = 800
Screen_Height = 600

#Creates the display screen and executes the screen
screen = pygame.display.set_mode((Screen_Width, Screen_Height))

#Rectangle is created as player that can be manipulated
player = pygame.Rect((150, 150, 20, 20))
run = True

#A while loop that keeps the GUI running and updating. Handles window closing - event handling
while run:

    screen.fill((0, 0, 0))

    pygame.draw.rect(screen, (255, 0, 0), player)

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player.move_ip(-1, 0)
    elif keys[pygame.K_RIGHT]: # function and logic class
        player.move_ip(1, 0)
    elif keys[pygame.K_UP]:
        player.move_ip(0, -1)
    elif keys[pygame.K_DOWN]:
        player.move_ip(0, 1)


    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    pygame.display.update()

pygame.quit()