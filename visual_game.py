import pygame

pygame.init()

screen = pygame.display.set_mode((900,600))

pygame.display.set_caption("Rock Paper Scissors")

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((30,30,50))
   

    pygame.display.update()

pygame.quit()