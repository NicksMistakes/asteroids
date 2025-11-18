import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state

def main(VERSION):
    print(f"Starting Asteroids with pygame version: {VERSION}")
    # Add your main program logic here
    print(f'Screen width: {SCREEN_WIDTH}')
    print(f'Screen height: {SCREEN_HEIGHT}')
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    # Clock
    clock = pygame.time.Clock()
    dt = 0
    while(True):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        log_state()
        screen.fill(color="black")
        pygame.display.flip()
        dt = clock.tick(60) / 1000
        #print(f'{dt}')


if __name__ == "__main__":
    # This block is executed only when the script is run directly.
    main('1.0 beta')
