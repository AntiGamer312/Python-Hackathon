import pygame

from globalstate import GlobalState

class Game():
    def __init__(self):

        pygame.init()

        self.DISPLAY = pygame.display.set_mode((400, 400))
        self.running = True

if __name__ == "__main__":
    GlobalState.game = Game()
    while GlobalState.game.running:
        print(True)