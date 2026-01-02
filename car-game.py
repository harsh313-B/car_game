import pygame
import time
import random
import traceback

pygame.init()

w_width = 500 
w_height = 500
window = pygame.display.set_mode((w_width, w_height))
pygame.display.set_caption("Car race")

# game varibles
clock = pygame.time.Clock()
font = pygame.font.SysFont("helvetica", 50, 1, 1)
bg_speed = 5 
font2 = pygame.font.SysFont("helvetica", 20, 1,)
score = 0
level = 1
next_level = 5

def safe_load(path, fallback_size=(32, 32), col=(255, 0, 255)):
    try:
        return pygame.image.load(path)
    except Exception as e:
        print(f"Warning: failed to load {path}: {e}")
        surf = pygame.Surface(fallback_size)
        surf.fill(col)
        return surf

# sizing constants (declare before loading images)
CAR_WIDTH = 28
CAR_HEIGHT = 54
GRASS_WIDTH = 90
WHITE_LINE_WIDTH = 10
YELLOW_LINE_WIDTH = 10
YELLOW_LINE_HEIGHT = 100

# importing images (use safe_load so missing files don't crash)
car_img = safe_load("/home/raven/Public/car_game/img/car1.png", (CAR_WIDTH, CAR_HEIGHT))
grass = safe_load("/home/raven/Public/car_game/img/grass.jpg", (GRASS_WIDTH, w_height), (50, 200, 50))
yellow_line = safe_load("/home/raven/Public/car_game/img/yellow_line.jpg", (YELLOW_LINE_WIDTH, YELLOW_LINE_HEIGHT), (255, 200, 0))
white_line = safe_load("/home/raven/Public/car_game/img/Gemini_Generated_Image_v42ojev42ojev42o.png", (WHITE_LINE_WIDTH, w_height), (255, 255, 255))
enemy_car_imgs = [safe_load("/home/raven/Public/car_game/img/car2.png", (CAR_WIDTH, CAR_HEIGHT)), safe_load("/home/raven/Public/car_game/img/car3.png", (CAR_WIDTH, CAR_HEIGHT))]


# scale images to fit window layout
car_img = pygame.transform.scale(car_img, (CAR_WIDTH, CAR_HEIGHT))
grass = pygame.transform.scale(grass, (GRASS_WIDTH, w_height))
white_line = pygame.transform.scale(white_line, (WHITE_LINE_WIDTH, w_height))
yellow_line = pygame.transform.scale(yellow_line, (YELLOW_LINE_WIDTH, YELLOW_LINE_HEIGHT))

# ensure enemy images are scaled to car size
for i in range(len(enemy_car_imgs)):
    enemy_car_imgs[i] = pygame.transform.scale(enemy_car_imgs[i], (CAR_WIDTH, CAR_HEIGHT))

# road layout
road_left = GRASS_WIDTH
road_right = w_width - GRASS_WIDTH
center_x = (road_left + road_right) // 2 - (YELLOW_LINE_WIDTH // 2)

# simple background surface used by the menu
bg = pygame.Surface((w_width, w_height))
bg.fill((136, 134, 134))

# displaying text on the screen
def text_display(score, level, next_level):
    score_text = font2.render("score : " + str(score), 1, "black")
    window.blit(score_text, (0,0))
    level_text = font2.render("level " + str(level), 1, "black")
    window.blit(level_text, (w_width - level_text.get_width(), 0))

# Font settings
font3 = pygame.font.SysFont(None, 30)

# Button class
class Button():
    def __init__(self, x, y, width, height, text, action):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.action = action

    def draw(self):
        pygame.draw.rect(window, "white", self.rect)
        pygame.draw.rect(window, "black", self.rect, 3)
        text_surface = font3.render(self.text, True, "black")
        text_rect = text_surface.get_rect(center=self.rect.center)
        window.blit(text_surface, text_rect)

    def perform_action(self):
        self.action()

# Start the game function
def start_game():

    class Car:
        def __init__(self, x, y):
            self.x = x
            self.y = y
            self.width = CAR_WIDTH
            self.height = CAR_HEIGHT
            self.vel = 4

        def draw(self, window):
            window.blit(car_img, (self.x, self.y))

    # define the enemy car class
    class EnemyCar(Car):
        def __init__(self, x, y, img):
            super().__init__(x, y)
            self.img = img
            self.width = CAR_WIDTH
            self.height = CAR_HEIGHT
            self.vel = 2

        def move(self):
            self.y += self.vel

        def draw(self, window):
            # avoid drawing on top of another enemy at the same position
            for enemy_car in enemy_cars:
                if enemy_car is not self:
                    if (
                        self.y + self.height >= enemy_car.y
                        and self.y <= enemy_car.y + enemy_car.height
                        and self.x + self.width >= enemy_car.x
                        and self.x <= enemy_car.x + enemy_car.width
                    ):
                        return
            window.blit(self.img, (self.x, self.y))

    # create a list of enemy cars
    enemy_cars = []

    # create enemy cars and add them to the list
    for i in range(3):
        x = random.randint(road_left, road_right - CAR_WIDTH)
        y = random.randint(-500, -50)
        img = random.choice(enemy_car_imgs)
        enemy_car = EnemyCar(x, y, img)
        enemy_cars.append(enemy_car)


    def drawing_background():
        # Calculate the y position for each background element based on the scrolling speed and offset
        bg_y = pygame.time.get_ticks() // bg_speed

        # Draw the background elements at their corresponding positions
        window.blit(grass, (0, bg_y % w_height - w_height))
        window.blit(grass, (420, bg_y % w_height - w_height))
        window.blit(white_line, (90, bg_y % w_height - w_height))
        window.blit(white_line, (405, bg_y % w_height - w_height))
        window.blit(yellow_line, (225, bg_y % w_height - w_height))
        window.blit(yellow_line, (225, (bg_y + 100) % w_height - w_height))
        window.blit(yellow_line, (225, (bg_y + 200) % w_height - w_height))
        window.blit(yellow_line, (225, (bg_y + 300) % w_height - w_height))
        window.blit(yellow_line, (225, (bg_y + 400) % w_height - w_height))

        # Draw the background elements at their corresponding positions for the bottom part
        window.blit(grass, (0, bg_y % w_height))
        window.blit(grass, (420, bg_y % w_height))
        window.blit(white_line, (90, bg_y % w_height))
        window.blit(white_line, (405, bg_y % w_height))
        window.blit(yellow_line, (225, bg_y % w_height))
        window.blit(yellow_line, (225, (bg_y + 100) % w_height))
        window.blit(yellow_line, (225, (bg_y + 200) % w_height))
        window.blit(yellow_line, (225, (bg_y + 300) % w_height))
        window.blit(yellow_line, (225, (bg_y + 400) % w_height))

    #drawing on the window surface
    def DrawInGameLoop():
        clock.tick(60)
        window.fill((136, 134, 134))
        drawing_background()
        try:
            maincar.draw(window)
        except Exception as e:
            print("Error in maincar.draw():", e)
            traceback.print_exc()

        # draw all enemy cars
        for enemy_car in enemy_cars:
            try:
                enemy_car.draw(window)
            except Exception as e:
                print("Error in enemy_car.draw():", e)
                traceback.print_exc()

        text_display(score, level, next_level)
        pygame.display.flip()

    #creating objects, center car on road
    start_x = (road_left + road_right) // 2 - (CAR_WIDTH // 2)
    start_y = w_height - CAR_HEIGHT - 20
    maincar = Car(start_x, start_y)

    #adding crash condition
    def crash():
        text = font.render("CAR CRASHED", 1, (0, 0, 0))
        window.blit(text, (95, 250))
        pygame.display.flip()
        pygame.time.delay(1500)
        maincar.x = start_x
        maincar.y = start_y

        # reset global game state
        global score, level, next_level, bg_speed
        score = 0
        level = 1
        next_level = 5
        bg_speed = 5

        # reset the position and speed of all enemy cars
        for enemy_car in enemy_cars:
            enemy_car.x = random.randint(road_left, road_right - CAR_WIDTH)
            enemy_car.y = random.randint(-500, -50)
            enemy_car.img = random.choice(enemy_car_imgs)
            enemy_car.vel = 2

    #game loop
    run = True
    def game_loop():
        nonlocal run
        global score, level, next_level, bg_speed
        while run:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    run = False

            if maincar.x < road_left or maincar.x > road_right - maincar.width:     
                crash()

            # adding defficulty levels
            if score >= next_level:
                level += 1
                next_level += 5
                if bg_speed > 1:
                    bg_speed -= 1
                else :
                    bg_speed = 1

            #handling keyboard events
            keys = pygame.key.get_pressed()

            if keys[pygame.K_LEFT] and maincar.x > road_left:
                maincar.x -= maincar.vel

            elif keys[pygame.K_RIGHT] and maincar.x < road_right - maincar.width:
                maincar.x += maincar.vel

            if keys[pygame.K_UP] and maincar.y > 0:
                maincar.y -= maincar.vel

            elif keys[pygame.K_DOWN] and maincar.y < w_height - maincar.height:
                maincar.y += maincar.vel

            # move all enemy cars
            for enemy_car in enemy_cars:
                enemy_car.move()

                # check for collision with main car
                if (enemy_car.x < maincar.x + maincar.width and
                    enemy_car.x + enemy_car.width > maincar.x and
                    enemy_car.y < maincar.y + maincar.height and
                    enemy_car.y + enemy_car.height > maincar.y):
                    crash()

                # if enemy car goes off the screen, reset its position
                if enemy_car.y > w_height:
                    # increment score when player successfully avoids an enemy
                    score += 1

                    enemy_car.x = random.randint(road_left, road_right - CAR_WIDTH)
                    enemy_car.y = random.randint(-500, -50)
                    enemy_car.img = random.choice(enemy_car_imgs)
                    enemy_car.vel = 2

            DrawInGameLoop()

    game_loop()
    # return to menu without quitting pygame so menu can continue
    return

# Quit the game function
import sys

def quit_game():
    pygame.quit()
    sys.exit()

# Create buttons
start_button = Button(200, 200, 100, 100, "Start", start_game)
quit_button = Button(200, 320, 100, 100, "Quit", quit_game)

# Menu loop
menu_running = True
while menu_running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = pygame.mouse.get_pos()
            if start_button.rect.collidepoint(mouse_pos):
                start_button.perform_action()
            elif quit_button.rect.collidepoint(mouse_pos):
                quit_button.perform_action()
        elif event.type == pygame.MOUSEMOTION:
            mouse_pos = pygame.mouse.get_pos()
            #start_button.check_hover(mouse_pos)
            #quit_button.check_hover(mouse_pos)

    window.blit(bg, (0,0))

    start_button.draw()
    quit_button.draw()

    pygame.display.flip()