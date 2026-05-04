# Example file showing a circle moving on screen
import pygame

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True
dt = 0

class sawblade:
   def __init__(self, saw_radius, speed_x, speed_y, pos_x, pos_y, dt):
      self.saw_pos = pygame.Vector2(pos_x, pos_y)
      self.saw_speed = pygame.Vector2(speed_x, speed_y)
      self.saw_radius = saw_radius
      self.dt = dt
   
   def draw(self):
      pygame.draw.circle(screen, "white", self.saw_pos, self.saw_radius)

   def update(self, dt):
      self.saw_pos.y += (self.saw_speed.y * dt)
      self.saw_pos.x += (self.saw_speed.x * dt)

      # Hitting the bottom wall
      if(self.saw_pos.y >= screen.get_height() - self.saw_radius):
         self.saw_pos.y = screen.get_height() - self.saw_radius
         self.saw_speed.y = -self.saw_speed.y
      
      # Hitting the right wall
      if(self.saw_pos.x >= screen.get_width() - self.saw_radius):
         self.saw_pos.x = screen.get_width() - self.saw_radius
         self.saw_speed.x = -self.saw_speed.x

      # Hitting the left wall
      if(self.saw_pos.x <= self.saw_radius):
         self.saw_pos.x = self.saw_radius
         self.saw_speed.x = -self.saw_speed.x


#Constants
gravity = 500
saw_radius = 40

saw = sawblade(40, -300, 500, screen.get_width() / 2, 0, dt)

while running:
   dt = clock.tick(60) / 1000
   # poll for events
   # pygame.QUIT event means the user clicked X to close your window
   for event in pygame.event.get():
      if event.type == pygame.QUIT:
         running = False

   # fill the screen with a color to wipe away anything from last frame
   screen.fill("black")
   saw.update(dt)
   saw.draw()
   
   pygame.display.flip()

pygame.quit()