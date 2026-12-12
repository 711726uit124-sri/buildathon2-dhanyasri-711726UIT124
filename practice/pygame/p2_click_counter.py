"""
🟡 MEDIUM · Exercise P2: Click counter
Task: count mouse clicks anywhere in the window, and show the count as text in the middle.

There is NO solution for this one: you write it. The starter code below already runs
(a dark window that you can close). Do the TODOs one at a time and run it after each one.

Run it (terminal in the practice/pygame folder):
    python p2_click_counter.py

Stuck? Ask your AI tutor: "I'm on TODO 1 of practice P2. Give me one hint, not the answer."
"""
import pygame

pygame.init()

WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("P2 - Click Counter")

font = pygame.font.SysFont(None, 72)

clock = pygame.time.Clock()
clicks = 0
dots = []
running = True

while running:
    # 1. EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # TODO 1: if this event is a mouse click, add 1 to clicks.
        if event.type == pygame.MOUSEBUTTONDOWN:
            clicks = clicks + 1
            dots.append(event.pos)

    # 3. DRAW
    screen.fill((30, 30, 46))

    # TODO 2: show the text "Clicks: 5" in the middle
    text = font.render(f"Clicks: {clicks}", True, (255, 255, 255))
    screen.blit(text, text.get_rect(center=(400, 300)))

    # TODO 3 (extra): draw a small circle wherever you click.
    for x, y in dots:
        pygame.draw.circle(screen, (255, 200, 0), (x, y), 10)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()