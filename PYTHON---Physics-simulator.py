import pygame
import random
import math

# --- Configuration ---
WIDTH, HEIGHT = 800, 600
FPS = 60
GRAVITY = 0.5       # Downward acceleration per frame
BOUNCE = 0.7        # Energy retained after bounce (0.7 = 70%)
FRICTION = 0.999    # Air resistance

# --- Colors ---
BACKGROUND = (15, 15, 20)  # Dark sleek background
WHITE = (255, 255, 255)

class Particle:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.radius = random.randint(10, 20)
        # Random initial velocity (burst effect)
        self.dx = random.uniform(-5, 5) 
        self.dy = random.uniform(-5, 5)
        # Random color based on nature tones
        self.color = (random.randint(50, 100), random.randint(150, 255), random.randint(100, 200))

    def move(self):
        # 1. Apply Gravity
        self.dy += GRAVITY
        
        # 2. Apply Friction (Air resistance)
        self.dx *= FRICTION
        self.dy *= FRICTION

        # 3. Update Position
        self.x += self.dx
        self.y += self.dy

        # 4. Wall Collisions (X-axis)
        if self.x > WIDTH - self.radius:
            self.x = WIDTH - self.radius
            self.dx *= -BOUNCE # Reverse direction and lose energy
        elif self.x < self.radius:
            self.x = self.radius
            self.dx *= -BOUNCE

        # 5. Floor/Ceiling Collisions (Y-axis)
        if self.y > HEIGHT - self.radius:
            self.y = HEIGHT - self.radius
            self.dy *= -BOUNCE
            # Stop micro-bouncing when near the ground
            if abs(self.dy) < 1:
                self.dy = 0
        elif self.y < self.radius:
            self.y = self.radius
            self.dy *= -BOUNCE

    def draw(self, screen):
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.radius)
        # Optional: Add a white outline for contrast
        pygame.draw.circle(screen, WHITE, (int(self.x), int(self.y)), self.radius, 1)

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Physics Sandbox - Click to Spawn")
    clock = pygame.time.Clock()

    particles = []
    running = True

    while running:
        # --- Event Handling ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                # Spawn a particle at mouse position
                mx, my = pygame.mouse.get_pos()
                particles.append(Particle(mx, my))

        # --- Update Physics ---
        for p in particles:
            p.move()

        # --- Draw ---
        screen.fill(BACKGROUND)
        for p in particles:
            p.draw(screen)

        # Display instruction text
        font = pygame.font.SysFont("Arial", 18)
        text = font.render(f"Particles: {len(particles)} (Click to add)", True, WHITE)
        screen.blit(text, (10, 10))

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()

if __name__ == "__main__":
    main()
