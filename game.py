import sys
import pygame
from settings import WIDTH, HEIGTH, FPS

# инициализация всех модулей Pygame

# создаем игровое окно
screen = pygame.display.set_mode((WIDTH, HEIGTH))
pygame.display.set_caption("Bootcamp Platformer")

clock = pygame.time.Clock()

running = True 

# главный игровой цикл
while running:
    clock.tick(FPS)
    # обработка событий
    # {1, 2, 3, 4}
    for event in pygame.event.get():
        # если пользователь нажал на крестик
        # 3 < 9   9 > 0    6 == 6
        if event.type == pygame.QUIT:
            running = False

    screen.fill((0, 0, 0)) 
    pygame.display.flip() 

pygame.quit()
sys.exit()
