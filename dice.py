import pygame
import random
import sys

pygame.init()

# Screen setup
WIDTH, HEIGHT = 400, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🎲 Dice Roller with Animation")

# Load dice images (d1.png - d6.png)
dice_images = [pygame.image.load(f"d{i}.png") for i in range(1, 7)]
dice_images = [pygame.transform.scale(img, (150, 150)) for img in dice_images]

# Colors
WHITE = (255, 255, 255)
GREEN = (50, 168, 82)
GRAY = (200, 200, 200)
DARK_GRAY = (100, 100, 100)

# Font
font = pygame.font.SysFont(None, 32)

# Button class
class Button:
    def __init__(self, x, y, w, h, text):
        self.rect = pygame.Rect(x, y, w, h)
        self.text = text

    def draw(self, screen):
        pygame.draw.rect(screen, GRAY, self.rect)
        pygame.draw.rect(screen, DARK_GRAY, self.rect, 3)
        txt_surface = font.render(self.text, True, (0, 0, 0))
        txt_rect = txt_surface.get_rect(center=self.rect.center)
        screen.blit(txt_surface, txt_rect)

    def is_clicked(self, pos):
        return self.rect.collidepoint(pos)

# Create a roll button
roll_button = Button(125, 300, 150, 50, "Roll Dice")

# Function for rolling animation
def roll_animation():
    for _ in range(10):  # 10 frames of animation
        temp_dice = random.randint(1, 6)
        screen.fill(GREEN)
        screen.blit(dice_images[temp_dice-1], (125, 100))
        roll_button.draw(screen)
        text = font.render("Rolling...", True, WHITE)
        screen.blit(text, (140, 50))
        pygame.display.update()
        pygame.time.delay(100)  # 100 ms per frame

def main():
    dice_value = 0
    running = True
    
    while running:
        screen.fill(GREEN)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                if roll_button.is_clicked(event.pos):
                    roll_animation()  # play rolling animation
                    dice_value = random.randint(1, 6)  # final dice value
        
        # Draw dice
        if dice_value != 0:
            screen.blit(dice_images[dice_value-1], (125, 100))
        
        # Draw button
        roll_button.draw(screen)
        
        # Instruction
        text = font.render("Click the button to roll the dice!", True, WHITE)
        screen.blit(text, (50, 50))
        
        pygame.display.update()
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
