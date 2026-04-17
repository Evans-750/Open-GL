import pygame
#Name:Evans Muriithi Kalawa
#Reg No:SCT211-0421/2023
# Initialize pygame
pygame.init()

# Window setup
WIDTH, HEIGHT = 600, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Bresenham Circle - Python")

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
CYAN = (0, 255, 255)

# Coordinate transformation (OpenGL → screen)
def to_screen(x, y):
    return int(WIDTH/2 + x*20), int(HEIGHT/2 - y*20)

# Plot 8 symmetric points
def plot_points(xc, yc, x, y, color):
    points = [
        (xc + x, yc + y),
        (xc - x, yc + y),
        (xc + x, yc - y),
        (xc - x, yc - y),
        (xc + y, yc + x),
        (xc - y, yc + x),
        (xc + y, yc - x),
        (xc - y, yc - x)
    ]

    for px, py in points:
        sx, sy = to_screen(px, py)
        pygame.draw.circle(screen, color, (sx, sy), 2)

# Bresenham circle
def draw_circle(xc, yc, r, color):
    x = 0
    y = r
    d = 3 - 2 * r

    while y >= x:
        plot_points(xc, yc, x, y, color)

        if d < 0:
            d = d + 4 * x + 6
        else:
            d = d + 4 * (x - y) + 10
            y -= 1
        x += 1

# Fill circle (brute force)
def fill_circle(xc, yc, r, color):
    for y in range(-r, r+1):
        for x in range(-r, r+1):
            if x*x + y*y <= r*r:
                sx, sy = to_screen(xc + x, yc + y)
                pygame.draw.circle(screen, color, (sx, sy), 2)

# Main loop
running = True
while running:
    screen.fill(BLACK)

    # Circle 1: (3,5), radius 6 (outline)
    draw_circle(3, 5, 6, WHITE)

    # Circle 2: (-1,-1), radius 6 (filled cyan)
    fill_circle(-1, -1, 6, CYAN)

    # Optional outline
    draw_circle(-1, -1, 6, WHITE)

    pygame.display.flip()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

pygame.quit()