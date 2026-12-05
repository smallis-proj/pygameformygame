import pygame

pygame.init()

height = 300
width = 600

screen = pygame.display.set_mode([height, width])

run = True

while run:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      run = False

pygame.quit()
