import pygame

class Road(pygame.sprite.Sprite):
    def __init__(self, x, y, width, height):
        super().__init__()
        self.image = pygame.Surface((width, height))
        self.image.fill((50, 50, 50))
        self.rect = self.image.get_rect(topleft=(x, y))
