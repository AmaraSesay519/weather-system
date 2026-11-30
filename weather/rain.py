import numpy as np

class Rain:
    def __init__(self, count, width, ground_top, ground_bottom):
        self.count = count
        self.width = width
        self.ground_top = ground_top
        self.ground_bottom = ground_bottom

        # x and y for every drop, stored in ONE big array
        self.pos = np.zeros((count, 2))
        self.pos[:, 0] = np.random.uniform(0, width, count)
        self.pos[:, 1] = np.random.uniform(-600, 0, count)

        # each drop has its own speed and its own landing y
        self.speed = np.random.uniform(500, 800, count)
        self.land_y = np.random.uniform(ground_top, ground_bottom, count)

    def update(self, dt, wind):
        self.pos[:, 1] += self.speed * dt      # fall down
        self.pos[:, 0] += wind * dt            # wind pushes sideways

        hit = self.pos[:, 1] >= self.land_y    # True for drops that landed
        hit_points = self.pos[hit].copy()      # remember where they landed

        # send landed drops back to the sky
        n = hit.sum()
        self.pos[hit, 0] = np.random.uniform(0, self.width, n)
        self.pos[hit, 1] = np.random.uniform(-100, 0, n)
        self.land_y[hit] = np.random.uniform(self.ground_top, self.ground_bottom, n)

        self.pos[:, 0] %= self.width           # wrap around the sides
        return hit_points                      # used for splashes later

    def draw(self, screen, wind):
        import pygame
        for x, y in self.pos:
            if y > 0:
                pygame.draw.line(screen, (170, 190, 220),
                                 (x, y), (x - wind * 0.02, y - 12), 1)