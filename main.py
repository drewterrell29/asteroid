import pygame, sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, PLAYER_SHOOT_SPEED
from logger import log_state,log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot


def main():
    VERSION = pygame.version.ver
    print(f"Starting Asteroids with pygame version: {VERSION}")

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)

    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    clock = pygame.time.Clock()
    dt = 0

    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)
    asteroidfield = pygame.sprite.Group()
    AsteroidField.containers = (asteroidfield, updatable)
    asteroid_field = AsteroidField()

    # Shots
    shots = pygame.sprite.Group()
    Shot.containers = (shots, updatable, drawable)



    while True:
        log_state()
        for event in pygame.event.get():
          if event.type == pygame.QUIT:
              return
          else:
            pass
        screen.fill("black")
        updatable.update(dt)
        for i in asteroids:
           if i.collides_with(player):
              log_event("player_hit")
              print("Game over!")
              sys.exit()
        for sprite in drawable:
            sprite.draw(screen)
        for i in shots:
            for j in asteroids:
                if i.collides_with(j):
                    log_event("asteroid_shot")
                    i.kill()
                    j.split()
        pygame.display.flip()
        delta = clock.tick(60)
        dt = delta / 1000
        #print(dt)



if __name__ == "__main__":
    main()
