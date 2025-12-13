import pygame

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0) #player
GREEN = (0, 255, 0) #End Goal
BLUE = (0, 0, 255) #Walls

class Window:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Maze Game")
        #Source: Stackoverflow website
        self.font = pygame.font.SysFont("arial", 30)
        self.small_font = pygame.font.SysFont("arial", 20)

    def draw_start(self, name_input: str) -> None:
        """
        The first screen asking for user name
        :param name_input: User name
        """
        self.screen.fill(BLACK)

        #Source: Stackoverflow webiste
        user_input = self.font.render("ENTER USER NAME:", True, WHITE)
        intro = self.small_font.render("Press ENTER to start", True, GREEN)

        #Input Box
        pygame.draw.rect(self.screen, WHITE, (200, 250, 400, 50))
        text_surface = self.font.render(name_input, True, BLUE)

        #Draw text to screen
        self.screen.blit(user_input, (260, 200))
        self.screen.blit(text_surface, (210, 260))
        self.screen.blit(intro, (300, 320))

        pygame.display.update() # Updates the screen

    def draw_game(self, py_sprite, end_rect) -> None:
        """
        Draws the game screen with active gameplay state - Player, Maze and end goal

        """
        self.screen.fill(BLACK)

        #Green end zone
        pygame.draw.rect(self.screen, GREEN, end_rect)

        #Walls and player
        py_sprite.draw(self.screen)

        pygame.display.update()

    def draw_end_screen(self, name: str, final_time: float) -> None:
        """
        Final Summary Screen
        :param name: Displays name
        :param final_time: Displays final time

        """

        self.screen.fill(BLACK)

        #Source: Stackoverflow website
        message1 = self.font.render("CONGRATS!! MAZE COMPLETED!", True, GREEN)
        message2 = self.small_font.render(f"Player: {name}", True, WHITE)
        message3 = self.small_font.render(f"Final Time: {final_time:.2f} seconds", True, WHITE)
        message4 = self.small_font.render("Press Q to quit", True, BLUE)

        self.screen.blit(message1, (200, 250))
        self.screen.blit(message2, (260, 200))
        self.screen.blit(message3, (300, 320))
        self.screen.blit(message4, (400, 400))

        pygame.display.update()