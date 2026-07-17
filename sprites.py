import pygame
from settings import TILE_SIZE, TILE_GROUND_IMG, INTERACTIVE_TILE_IMG

class Tile(pygame.sprite.Sprite):
    def __init__(self, x, y, tile_type):
        # подключение родительских свойств
        super().__init__() 
        self.tile_type = tile_type 
        self.image = pygame.image.load(TILE_GROUND_IMG).convert_alpha()
        self.image = pygame.transform.scale(
            self.image, (TILE_SIZE, TILE_SIZE)
        )
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

