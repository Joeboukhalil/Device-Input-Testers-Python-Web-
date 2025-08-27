import pygame
import sys

pygame.init()

# Create a window
screen = pygame.display.set_mode((600, 400))
pygame.display.set_caption("Full Mouse Tester")

# Fonts & Colors
font = pygame.font.Font(None, 32)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED   = (200, 0, 0)

# Double click timing
last_click_time = 0
DOUBLE_CLICK_DELAY = 400  # milliseconds

# Store last action
last_action = "No action yet"

running = True
while running:
    screen.fill(WHITE)

    # Get mouse position
    x, y = pygame.mouse.get_pos()
    pos_text = font.render(f"Mouse Position: {x}, {y}", True, BLACK)
    screen.blit(pos_text, (50, 50))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Mouse button pressed
        if event.type == pygame.MOUSEBUTTONDOWN:
            current_time = pygame.time.get_ticks()

            if event.button == 1:  # Left click
                if current_time - last_click_time <= DOUBLE_CLICK_DELAY:
                    last_action = "Left Button Double Clicked"
                else:
                    last_action = "Left Button Clicked"
                last_click_time = current_time

            elif event.button == 2:  # Middle click
                last_action = "Middle Button Clicked"

            elif event.button == 3:  # Right click
                last_action = "Right Button Clicked"

            elif event.button == 4:  # Scroll up
                last_action = "Scroll Wheel Up"

            elif event.button == 5:  # Scroll down
                last_action = "Scroll Wheel Down"

    # Show last action
    action_text = font.render(f"Last Action: {last_action}", True, RED)
    screen.blit(action_text, (50, 120))

    pygame.display.flip()

pygame.quit()
sys.exit()
