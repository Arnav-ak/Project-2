import pygame
import time
from GUI import Window, SCREEN_HEIGHT, SCREEN_WIDTH, RED, BLUE
from CSV import player_data

#Maze Map (W = Walls, E = End)
Level_Map = [
    "WWWWWWWWWWWWWWWWWWWW",
    "W                  W",
    "W WWWWWWWWWWWWWWWW W",
    "W W                W",
    "W W WWWWWWWW WWWWW W",
    "W W W            W W",
    "W W WWWWWWWWWWWWW  W",
    "W    W           W E",
    "WWWWWWWWWWWWWWWWWWWW",
]

class Wall(pygame.sprite.Sprite):
    def __init__(self, x, y, size):
        super().__init__()
        self.image = pygame.Surface((size, size))
        self.image.fill(BLUE)
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y, walls):
        super().__init__()
        self.image = pygame.Surface((20, 20))
        self.image.fill(RED)
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        self.walls = walls
        self.speed = 5

    def update(self, keys):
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
            if dx > 0:
                self.rect.right = wall.rect.left
            if dx < 0:
                self.rect.left = wall.rect.right

        #Y movement and Collision
        self.rect.y += dy
        wall_hits = pygame.sprite.spritecollide(self, self.walls, False)
        for wall in wall_hits:
            if dy > 0:
                self.rect.right = wall.rect.top
            if dy < 0:
                self.rect.left = wall.rect.bottom

class GameControl:
    """
    Main operations of the game - Start, Play, End
    """
    def __init__(self):
        pygame.init()
        self.window = Window()
        self.clock = pygame.time.Clock()
        self.state = "START"
        self.user_name = ""

        self.setup_maze()

    def setup_maze(self):
        self.all_sprites = pygame.sprite.Group()
        self.walls = pygame.sprite.Group()
        block_size = 40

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

    def run(self):
        """
        Mian loop of the game
        """
        game_running = True
        start_time = 0
        final_time = 0

        while game_running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    game_running = False

                if self.state == "START" and event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_BACKSPACE:
                        self.user_name = self.user_name[:-1]
                    elif event.key == pygame.K_RETURN:
                        if len(self.user_name) > 0 and self.user_name.isalnum():
                            self.state = "PLAYING"
                            start_time = time.time()

                    else:
                        if len(self.user_name) < 15:
                            self.user_name += event.unicode

                if self.state == "END" and event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_running = False

            if self.state == "START":
                self.window.draw_start(self.user_name)

            elif self.state == "PLAYING":
                keys = pygame.key.get_pressed()
                self.player.update(keys)

                #Check for the win condition
                if self.player.rect.colliderect(self.end_rect):
                    final_time = time.time() - start_time
                    player_data(self.user_name, final_time)
                    self.state = "END"

                self.window.draw_game(self.all_sprites, self.end_rect)

            elif self.state == "END":
                self.window.draw_end_screen(self.user_name, final_time)

            self.clock.tick(60)

        pygame.quit()
