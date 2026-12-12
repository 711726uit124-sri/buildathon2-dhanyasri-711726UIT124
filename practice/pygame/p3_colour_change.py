"""
🔴 HARD · Exercise P3: Colour change
Task: the background changes to a random colour each time you press SPACE.

1. Copy the code from 03-PRACTICE.md, Exercise P3, below this box, and read "How it works".
2. Run it (terminal in the practice/pygame folder):
       python p3_colour_change.py
   Close the window to stop.
3. "Your turn": add the R / G / B keys from the guide, so this file shows YOUR work.
4. Push your practice (see the end of 03-PRACTICE.md).
"""


# Put the code from the guide here.
import random
import pygame

pygame.init()

WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("P3 - Colour Change")

font = pygame.font.SysFont(None, 48)

clock = pygame.time.Clock()
bg_color = (30, 30, 46)
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bg_color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
            if event.key == pygame.K_r:
                bg_color = (255, 0, 0)
            if event.key == pygame.K_g:
                bg_color = (0, 255, 0)
            if event.key == pygame.K_b:
                bg_color = (0, 0, 255)

    screen.fill(bg_color)

    text = font.render("Press SPACE / R / G / B", True, (255, 255, 255))
    screen.blit(text, text.get_rect(center=(400, 300)))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()