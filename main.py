import pygame
import random
import math

pygame.init()

FPS = 60

WIDTH,Height = 700,700

Rows=4
Cols=4

Rows_Height = Height//Rows
Cols_Width = WIDTH//Cols

outline_Color = (150,200,175)
outline_thickness = 10
background_color = (220,192,180)
Font_color = (110,98,88)

Font = pygame.font.SysFont("comicsans",60,bold=True)
Move_vel=20

Window = pygame.display.set_mode((WIDTH,Height))
pygame.display.set_caption("2048")

class tile:
    COLORS=[
        (12, 188, 74),

        (231, 59, 140),

        (45, 102, 214),

        (200, 17, 89),

        (63, 240, 156),

        (154, 71, 213),

        (247, 181, 29),

        (28, 219, 203),

        (111, 35, 176),
        ]
    
    def __init__(self,value,row,col):
        self.value = value
        self.row = row
        self.col = col
        self.x = col * Cols_Width
        self.y = row * Rows_Height

    def get_color(self):
        color_index = int(math.log2(self.value)) - 1
        color = self.COLORS[color_index]
        return color

    def draw(self, window):
        color=self.get_color()
        pygame.draw.rect(window, color, (self.x, self.y, Cols_Width,Rows_Height))
        
        text = Font.render(str(self.value),1,Font_color)
        window.blit(text,
                    (
                        self.x + (Cols_Width/2 - text.get_width()/2),
                        self.y + (Rows_Height/2 - text.get_height()/2)
                    ),
                    )

    def set_pos(self):
        pass

    def move(self, delta):
        pass


def Draw_grid(windows):
    for row in range(1,Rows):
        y = row * Rows_Height
        pygame.draw.line(windows,outline_Color,(0,y),(WIDTH,y),outline_thickness)

    for col in range(1,Cols):
        x=col*Cols_Width
        pygame.draw.line(windows,outline_Color,(x,0),(x,Height),outline_thickness)

    pygame.draw.rect(windows, outline_Color,(0,0,WIDTH,Height),outline_thickness)
    

def Draw(windows, tiles):
    windows.fill(background_color)

    for tile in tiles.values():
        tile.draw(windows)

    Draw_grid(windows)
    pygame.display.update()

def get_random_pos(tiles):
    row=None
    col=None
    while True:
        row = random.randrange(0,Rows)
        col = random.randrange(0,Cols)

        if f"{row}{col}" not in tiles:
            break
    return row,col

def generate_tiles():
    tiles={}
    for _ in range(2):
        row,col = get_random_pos(tiles)
        tiles[f"{row}{col}"]=tile(2,row,col)
    return tiles

def main(windows):
    clock = pygame.time.Clock()
    run = True

    tiles = generate_tiles()

    while run:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                break
        
        Draw(windows, tiles)

    pygame.quit()

if __name__ == "__main__":
    main(Window)

