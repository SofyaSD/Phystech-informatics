import pygame
from pygame.draw import *

pygame.init()

FPS = 30
screen = pygame.display.set_mode((400, 400))
# face
circle(screen, (255, 255, 0), (200, 200), 130)
circle(screen, (255, 153, 0), (200, 200), 130, 5)

# left eye
circle(screen,(255, 92, 51),(150, 180), 25)
circle(screen,(0, 0, 0),(150, 180), 25, 2)
circle(screen,(0, 0, 0),(150, 180), 10)
circle(screen,(255, 255, 255),(153, 178), 4)

#right eye
circle(screen,(255, 92, 51),(250, 180), 25)
circle(screen,(0, 0, 0),(250, 180), 25, 2)
circle(screen,(0, 0, 0),(250, 180), 10)
circle(screen,(255, 255, 255),(253, 178), 4)

#mouth
polygon(screen, (0, 0, 0), [(140, 250), (260, 250),
                               (260, 255), (140,255)])

pygame.display.update()
clock = pygame.time.Clock()
finished = False

while not finished:
    clock.tick(FPS)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            finished = True

pygame.quit()
