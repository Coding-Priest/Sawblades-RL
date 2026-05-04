# Example file showing a circle moving on screen
import pygame

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True
dt = 0

#Constants
gravity = 500
circle_radius = 40

player_pos = pygame.Vector2(screen.get_width() / 2, 0)
player_speed = pygame.Vector2(-300, 500)

while running:
   # poll for events
   # pygame.QUIT event means the user clicked X to close your window
   for event in pygame.event.get():
      if event.type == pygame.QUIT:
         running = False

   # fill the screen with a color to wipe away anything from last frame
   screen.fill("black")

   pygame.draw.circle(screen, "white", player_pos, circle_radius)
   player_pos.y += (player_speed.y * dt)
   player_pos.x += (player_speed.x * dt)

   # Hitting the ground
   if(player_pos.y >= screen.get_height() - circle_radius):
      player_pos.y = screen.get_height() - circle_radius
      player_speed.y = -player_speed.y
   
   # Hitting the right wall
   if(player_pos.x >= screen.get_width() - circle_radius):
      player_pos.x = screen.get_width() - circle_radius
      player_speed.x = -player_speed.x

   # Hitting the left wall
   if(player_pos.x <= circle_radius):
      player_pos.x = circle_radius
      player_speed.x = -player_speed.x

   pygame.display.flip()
   dt = clock.tick(60) / 1000

pygame.quit()