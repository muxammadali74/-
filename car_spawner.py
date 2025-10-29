import pygame
import random
from car import Car

class CarSpawner:
    def __init__(self, all_sprites):
        self.all_sprites = all_sprites
        self.spawn_delay = 1500  # миллисекунд между спавнами
        self.last_spawn = pygame.time.get_ticks()

    def update(self):
        now = pygame.time.get_ticks()
        if now - self.last_spawn >= self.spawn_delay:
            self.spawn_car()
            self.last_spawn = now

    def spawn_car(self):
        directions = ['right', 'left', 'up', 'down']
        direction = random.choice(directions)

        if direction == 'right':
            x, y = 0, random.choice([280, 355]) 
        elif direction == 'left':
            x, y = 800, random.choice([320, 395])
        elif direction == 'up':
            x, y = random.choice([360, 435]), 600
        else:  # down
            x, y = random.choice([385, 460]), 0

        car = Car(x, y, direction)
        self.all_sprites.add(car)
