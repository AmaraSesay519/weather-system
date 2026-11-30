import pygame

WIDTH, HEIGHT = 1000, 600
GROUND_TOP, GROUND_BOTTOM = 400, 600

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

running = True
while running:
    dt = clock.tick(60) / 1000.0     # seconds since last frame

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((40, 50, 70))                                   # sky
    pygame.draw.rect(screen, (110, 85, 60),
                     (0, GROUND_TOP, WIDTH, GROUND_BOTTOM - GROUND_TOP))  # ground
    pygame.display.flip()

pygame.quit()