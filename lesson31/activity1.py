import pygame

pygame.init()
screen=pygame.display.set_mode(400,350)
done=False 

while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done=True

pygame.draw.rect(screen,(78,0,37), pygame.Rect(30,30,40,20))

pygame.display.flip()


