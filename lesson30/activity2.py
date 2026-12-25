import pygame

pygame.init()

screen=pygame.display.set_mode(200,200)

pygame.display.set_caption("Image and baground")

baground_image=pygame.transform.scale(pygame.image.load('background.png').convert(),(100,100))

penguin_image=pygame.transferm.scale(pygame.image.load('penguin.png').convert_alpha(),(200,200))
penguin_rect=penguin_image.get_rect(center=(100,100 + 110))

text=pygame.font.Font(None,36).render("Hello World", True, pygame)

