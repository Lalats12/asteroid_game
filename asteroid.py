import pygame
import circleshape
import constants
import random
from logger import log_event
class Asteroid(circleshape.CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, constants.LINE_WIDTH)
    def update(self, dt):
        self.position += self.velocity * dt
    def split(self):
        self.kill()
        if self.radius < constants.ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        ran_angles = random.uniform(20,50)
        nu_velocity_1 = self.velocity.rotate(ran_angles)
        nu_velocity_2 = self.velocity.rotate(-ran_angles)
        nu_radius = self.radius - constants.ASTEROID_MIN_RADIUS
        nu_asteroid_1 = Asteroid(self.position.x, self.position.y, nu_radius)
        nu_asteroid_2 = Asteroid(self.position.x, self.position.y, nu_radius)
        nu_asteroid_1.velocity = nu_velocity_1
        nu_asteroid_2.velocity = nu_velocity_2