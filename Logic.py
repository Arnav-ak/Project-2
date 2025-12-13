import pygame
import time
from GUI import Window, RED, BLUE
from CSV import player_data

#Maze Map Layout Grid(W = Walls, E = End)
#Spaces = player path to the end
Level_Map = [
    # "WWWWWWWWWWWWWWWWWWWW",
    # "W           W      W",
    # "W W W WWWWW W WWWW W",
    # "W W W     W W    W W",
    # "W W WWWWW W W WW W W",
    # "W W     W   W  W   W",
    # "W WWWWW WWWWW WWWW W",
    # "W     W W        W W",
    # "WWWWW W W WWWWWW W W",
    # "W     W W      W W W",
    # "W WWWWW WWWWWW W W W",
    # "W W          W   W W",
    # "W W WWWWWWWWWWWW W W",
    # "W                W E",
    # "WWWWWWWWWWWWWWWWWWWW",

    "WWWWWWWWWWWWWWWWWWWW",
    "W                  W", # Start at (1,1)
    "W WWWWWW WWWWWWWWW W",
    "W W      W       W W",
    "W W WWWWWW WWWWW W W",
    "W W      W W     W W",
    "W WWWWWW W W WWWWW W",
    "W      W W W     W W",
    "WWWWWW W W WWWWW W W",
    "W      W W     W   W",
    "W WWWWWW WWWWW W WWW",
    "W W          W W   W",
    "W W WWWWWWWW W WWWWW",
    "W            W     E", # End at bottom right
    "WWWWWWWWWWWWWWWWWWWW",
]

class Wall(pygame.sprite.Sprite):
    """
    Creates the blues walls of the maze, converting the W's into actual pygame walls
    Inherited from pygame.sprite.Sprite - the builtin Pygame collision features
    """
    def __init__(self, x: int, y: int, size: int):
        super().__init__()
        self.image = pygame.Surface((size, size))
        self.image.fill(BLUE)
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)

class Player(pygame.sprite.Sprite):
    """
    Creates the Red Square Player icon which can be controlled by the user
    Sets the speed and size of the square
    Inherited from pygame.sprite.Sprite - the builtin Pygame collision features for the Red Square Player
    """
    def __init__(self, x: int, y: int, walls):
        super().__init__()
        self.image = pygame.Surface((20, 20))
        self.image.fill(RED)
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        self.walls = walls
        self.speed = 5

    def update(self, keys) -> None:
        """"
        Calculates the new position based on the leys pressed by user
        Takes in the input of the player - Up, Down, Left, and Right arrow as input
        Dx and Dy for Up down and side to side movement, takes in the wall argument to check for collision making sure the red (square) player stay within the maze
        """
        #Sources : Pygame Front page and Youtube video
        dx, dy = 0, 0
        if keys[pygame.K_LEFT]:
            dx = -self.speed
        if keys[pygame.K_RIGHT]:
            dx = self.speed
        if keys[pygame.K_UP]:
            dy = -self.speed
        if keys[pygame.K_DOWN]:
            dy = self.speed

        #X movement and collision
        self.rect.x += dx
        wall_hits = pygame.sprite.spritecollide(self, self.walls, False)
        for wall in wall_hits:
            if dx > 0: #Moving Right
                self.rect.right = wall.rect.left
            if dx < 0: #Moving Left
                self.rect.left = wall.rect.right

        #Y movement and Collision
        self.rect.y += dy
        wall_hits = pygame.sprite.spritecollide(self, self.walls, False)
        for wall in wall_hits:
            if dy > 0: #Moving down
                self.rect.bottom = wall.rect.top
            if dy < 0: #Moving Up
                self.rect.top = wall.rect.bottom

class GameControl:
    """
    Main Game - Start, Play, End
    Manages the different states of the game
    "START" state shows the name input screen
    "Playing" shows the game
    "END" shows the results
    """
    def __init__(self):
        pygame.init()
        self.window = Window()
        self.clock = pygame.time.Clock()
        self.state = "START"
        self.user_name = ""

        self.setup_maze()

    def setup_maze(self) -> None:
        """
        Parses the Level_Map maze gird and generates the spirite objects
        Source: Newbie Guide to Pygame website
        """
        # Source: Pygame.sprite website
        self.all_sprites = pygame.sprite.Group()
        self.walls = pygame.sprite.Group()
        block_size = 40

        #Loops through every row and character in the map list
        #Source: Pygame.sprite website and guide to pygame webiste
        for r, row in enumerate(Level_Map):
            for c, char in enumerate(row):
                x, y = c * block_size, r * block_size
                if char == 'W':
                    w = Wall(x, y, block_size)
                    self.walls.add(w)
                    self.all_sprites.add(w)
                elif char == 'E':
                    self.end_rect = pygame.Rect(x, y, block_size, block_size)

        # Player Creation
        self.player = Player(45, 45, self.walls)
        self.all_sprites.add(self.player)

    def run(self) -> None:
        """
        Main loop of the game
        It keeps the game window open and updates the screen until the user quits the game
        """
        game_running = True
        start_time = 0
        final_time = 0

        while game_running:
            #Event handeling - Checks for clicks and key presses - Source: Pygame Fornt page and Youtube video
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    game_running = False

                #Start Screen Name Input
                if self.state == "START" and event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_BACKSPACE:
                        self.user_name = self.user_name[:-1]
                    elif event.key == pygame.K_RETURN:
                        #Checks the length of the name and sees if it is alphanumeric
                        if len(self.user_name) > 0 and self.user_name.isalnum():
                            self.state = "PLAYING"
                            start_time = time.time()

                    else:
                        #Limits name length to 15 characters
                        if len(self.user_name) < 15:
                            self.user_name += event.unicode

                #End screen input, press "q" to quit the game
                if self.state == "END" and event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_running = False

            #Update Logic
            if self.state == "START":
                self.window.draw_start(self.user_name)

            elif self.state == "PLAYING":
                keys = pygame.key.get_pressed()
                self.player.update(keys)

                #Check for the win condition - If the player reached the Green end
                if self.player.rect.colliderect(self.end_rect):
                    final_time = time.time() - start_time
                    player_data(self.user_name, final_time)
                    self.state = "END" #switch to end screen

                #Draws the maze and player
                self.window.draw_game(self.all_sprites, self.end_rect)

            elif self.state == "END":
                #Draws the summary screen
                self.window.draw_end_screen(self.user_name, final_time)

            #Frame rate set to 60 FPS - Source : Pygame Front Page
            self.clock.tick(60)

        pygame.quit()
