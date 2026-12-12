"""
🟢 EASY · Exercise P1: Bouncing ball
Task: a ball moves diagonally and BOUNCES off all 4 walls.

1. TYPE the code from 03-PRACTICE.md, Exercise P1, below this box (replace the line that says so).
2. Run it (terminal in the practice/pygame folder):
       python p1_bounce.py
   Close the window to stop.
3. "Your turn": make the change from the guide, so this file shows YOUR work.
4. Push your practice (see the end of 03-PRACTICE.md).
"""
import pygame

# Type the rest of the code from the guide here.
import pygame

pygame.init()

WIDTH = 600
HEIGHT = 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Bouncing Ball")

WHITE = (255, 255, 255)
RED = (255, 0, 0)

x = 300
y = 200
dx = 5
dy = 4
radius = 20

clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    x = x + dx
    y = y + dy

    if x - radius < 0 or x + radius > WIDTH:
        dx = -dx
    if y - radius < 0 or y + radius > HEIGHT:
        dy = -dy

    screen.fill(WHITE)
    pygame.draw.circle(screen, RED, (x, y), radius)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()