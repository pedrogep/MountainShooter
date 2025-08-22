import pygame

print('Setup start')
pygame.init()
window = pygame.display.set_mode(size=(800, 480))
print('Setup end')

print('Loop Start')
while True:
    # Check fol all events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()  # close window
            quit()  # end game
