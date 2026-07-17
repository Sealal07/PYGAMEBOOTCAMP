import os 

# 1. Настройки экрана
WIDTH = 1024
HEIGTH = 768

FPS = 60 

# 2. Размеры игровых объектов
TILE_SIZE = 64
PLAYER_WIDTH = 80
PLAYER_HEIGHT = 80 

# 3. Пути к ассетам
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")

BG_IMG = os.path.join(ASSETS_DIR, "background", "bg.png")
TILE_GROUND_IMG = os.path.join(ASSETS_DIR, "tiles", "ground.png")
INTERACTIVE_TILE_IMG = os.path.join(ASSETS_DIR, "tiles", "block_active.png")
