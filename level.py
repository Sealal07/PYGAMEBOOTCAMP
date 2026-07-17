import pygame
from settings import TILE_SIZE
from sprites import Tile

class Level:
    def __init__(self):
        self.tiles = pygame.sprite.Group()
        self.setup_level() #сборка уровня

    def setup_level(self):
        with open("level.txt", "r") as file:
            level_map = file.readlines()
        for row_idx, row in enumerate(level_map):
            for col_idx, col in enumerate(row):
                