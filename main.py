import pygame
from settings import*
from ui import Button

def main():
    pygame.init()
    pygame.display.set_caption("Фортепіано")
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()

    keys = []
    key_width = WIdth // 8

    for i in range(7):
        x pos = i * key_width + 45
        sound_path = SOUND_FILES[i]

        btn = Button(
            x=x_pos,
            y=100,
            width=key_width - 2,
            height=250
            color=WHITE,
            sound_path=sound_path
        )
        key.append(btn)

    while True:
        screen.fill(GRAY)

        for event in pygame.event.get():
            if event.type == pygame.quit()
                return