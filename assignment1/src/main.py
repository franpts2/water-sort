import pygame

pygame.init()
screen = pygame.display.set_mode((800,600))
pygame.display.set_caption("Water Sort")
clock = pygame.time.Clock()

# game loop
running = True
while running:
    
    # 1. inputs
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
    # 2. draw things
    screen.fill((245, 173, 100)) # temp background
 
    # 3. update screen
    pygame.display.flip()
    clock.tick(60)
    
pygame.quit()
