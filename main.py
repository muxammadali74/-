import pygame
import random
from road import Road
from car_spawner import CarSpawner

WIDTH, HEIGHT = 800, 600
FPS = 30
NAVY = (12, 43, 78)
WHITE = (220,221,225)


pygame.init()
pygame.mixer.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Симуляция перекрестка')
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 50)
all_sprites = pygame.sprite.Group()

roadx1 = Road(0, 270, 800, 65)
roadx2 = Road(0, 345, 800, 65)
roady1 = Road(350, 0, 65, 600)
roady2 = Road(425, 0, 65, 600)


all_sprites.add(roady1)
all_sprites.add(roadx1)
all_sprites.add(roady2)
all_sprites.add(roadx2)
spawner = CarSpawner(all_sprites)


running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    spawner.update()
    all_sprites.update()

    screen.fill(WHITE)
    all_sprites.draw(screen)
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()