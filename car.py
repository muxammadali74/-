import pygame
import random

class Car(pygame.sprite.Sprite):
    def __init__(self, x, y, direction='right'):
        super().__init__()
        self.image = pygame.Surface((40, 20))
        self.color = random.choice([(200, 0, 0), (0, 200, 0), (0, 0, 200), (255, 255, 0)])
        self.image.fill(self.color)
        self.rect = self.image.get_rect(center=(x, y))
        self.direction = direction
        self.speed = random.uniform(1.5, 3.5)

    def update(self):
        if self.direction == 'right':
            self.rect.x += self.speed
            if self.rect.left > 800: self.kill()
        elif self.direction == 'left':
            self.rect.x -= self.speed
            if self.rect.right < 0: self.kill()
        elif self.direction == 'up':
            self.rect.y -= self.speed
            if self.rect.bottom < 0: self.kill()
        elif self.direction == 'down':
            self.rect.y += self.speed
            if self.rect.top > 600: self.kill()
