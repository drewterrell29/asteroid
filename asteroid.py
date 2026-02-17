from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
import pygame
from circleshape import CircleShape
from random import uniform
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    
    def update(self, dt):
        self.position += self.velocity * dt
    
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle = uniform(20,50)
            asteroid1 = self.velocity.rotate(angle)
            asteroid2 = self.velocity.rotate(-angle)
            radius = self.radius / 2
            Asteroid(self.position.x, self.position.y, radius).velocity = asteroid1 * 1.2
            Asteroid(self.position.x, self.position.y, radius).velocity = asteroid2 * 1.2