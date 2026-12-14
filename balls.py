import random
import pygame

pygame.init()
WIDTH, HEIGHT = 480, 320
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Bouncing balls")
clock = pygame.time.Clock()


class Ball:0

    def __init__(self, x, y):
        self.radius = random.randint(12, 22)
        self.x = min(max(x, self.radius), WIDTH - self.radius)  # start fully inside the window
        self.y = min(max(y, self.radius), HEIGHT - self.radius)
        self.vx = random.choice([-1, 1]) * random.uniform(1.5, 4)
        self.vy = random.choice([-1, 1]) * random.uniform(1.5, 4)
        self.color = (random.randint(0,50), random.randint(100, 255), random.randint(150, 255))

    def move(self):
        self.x += self.vx
        self.y += self.vy
        # Reaching an edge flips the speed in that direction, so the ball bounces back
        if self.x < self.radius or self.x > WIDTH - self.radius:
            self.vx = -self.vx
        if self.y < self.radius or self.y > HEIGHT - self.radius:
            self.vy = -self.vy

    def draw(self, surface):
        pygame.draw.circle(surface, self.color, (round(self.x), round(self.y)), self.radius)


balls = [Ball(random.randint(30, WIDTH - 30), random.randint(30, HEIGHT - 30)) for _ in range(8)]

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            raise SystemExit
        if event.type == pygame.MOUSEBUTTONDOWN:
            balls.append(Ball(*event.pos))  # a new ball where you clicked
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            balls.clear()

    for ball in balls:
        ball.move()

    screen.fill((15, 23, 42))
    for ball in balls:
        ball.draw(screen)
    pygame.display.flip()
    clock.tick(60)
