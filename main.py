import pygame
import sys

from constants import *
from player import *
from asteroidfield import *
from asteroid import Asteroid
from shot import *

def main():
    pygame.init()
    print("Starting Asteroids!")
    fps_clock = pygame.time.Clock()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    dt = 0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable, )
    Shot.containers = (shots, updatable, drawable)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        updatable.update(dt)

        screen.fill("black")

        for ast in asteroids:
            if player.collides_with(ast):
                print("Game over!")
                sys.exit()
            for bullet in shots:
                if bullet.collides_with(ast):
                    bullet.kill()
                    ast.split()

        for obj in drawable:
            obj.draw(screen)

        pygame.display.flip()
        dt = fps_clock.tick(60) / 1000
        

if __name__ == "__main__":
    main()