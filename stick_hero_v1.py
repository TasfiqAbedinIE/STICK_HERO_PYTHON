import pygame
from sys import exit
import random
import math

# Variables list #

width, height = 500, 800
FPS = 150
environment_index = 0
background_offset = 0.0
cloud_offset = 0.0
game_on = False
count = False
player_turn = 0
SCORE = 0
game_over = False

# Dimension of rectangle
rect_height = 200
rect_width = 100

rect_x = 0
rect_y = 600
random_x = 700
random_width = 200

rect_color = (0, 0, 0)

# Dimension of stick
stick_x1 = rect_width
stick_y1 = height - rect_height
stick_x2 = rect_width
stick_y2 = height - rect_height
stick_width = 4
stick_increment = 3
stick_length = 0

angle = 0
angular_velocity = math.radians(1)
stick_turn = False

stick_color = (0, 0, 0)

# Dimension of ball
circle_x1 = rect_width - 15
circle_y1 = height - rect_height - 15
circle_dia = 15

ball_color = (220, 47, 2)
ball_forward = False

rewind = False

player_1 = True
player_2 = False

# ----------------------------------- #

# Fundamental Part

pygame.init()
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("STICK HERO")
icon = pygame.image.load("assets/cloud_white.png").convert_alpha()
pygame.display.set_icon(icon)
clock = pygame.time.Clock()
test_font = pygame.font.Font('font/Pixeltype.ttf', 50)

BACKGROUND_STATES = [
    {
        "name": "Morning",
        "sky": "#90c2ff",
        "cloud": "#ffffff",
        "city": "#9aa7b1",
        "building": "#6b7b8c",
    },
    {
        "name": "Afternoon",
        "sky": "#fffeb0",
        "cloud": "#fff4d6",
        "city": "#b28d6f",
        "building": "#8f7055",
    },
    {
        "name": "Evening",
        "sky": "#ffe29c",
        "cloud": "#f5cfa8",
        "city": "#806674",
        "building": "#5f4b59",
    },
    {
        "name": "Night",
        "sky": "#212121",
        "cloud": "#3d3d3d",
        "city": "#2c2c2c",
        "building": "#1b1b1b",
    },
]

BACKGROUND_BUILDINGS = [
    (40, 60, 170),
    (130, 80, 140),
    (240, 55, 190),
    (310, 90, 145),
    (420, 60, 160),
    (490, 50, 210),
    (560, 30, 180),
    (600, 80, 110),
    (700, 90, 160),
]

BACKGROUND_CLOUDS = [
    (80, 120, 30),
    (120, 110, 25),
    (155, 125, 35),
    (320, 160, 28),
    (355, 150, 22),
    (390, 165, 30),
]


# ----------------------------------- #

# Class to build random numbers
class RandomNumber:
    def __init__(self):
        pass

    def random_x_build(self):
        random_x = random.randrange(200, 400)
        return random_x

    def random_width_build(self):
        random_width = random.randrange(15, 150)
        return random_width


# ----------------------------------- #

# Class to build rectangle
class Rectangle:
    def __init__(self, fix_height, width, rect_X, rect_Y):
        self.height = fix_height
        self.width = width
        self.rect_X = rect_X
        self.rect_Y = rect_Y

    def build_rectangle(self):
        pygame.draw.rect(screen, rect_color, [self.rect_X, self.rect_Y, self.width, self.height], 0)


# ------------------------------------------ #

# Class to build Ball
class Ball:
    def __init__(self, circle_x1, circle_y1, circle_dia, ball_color):
        self.circle_x1 = circle_x1
        self.circle_y1 = circle_y1
        self.circle_dia = circle_dia
        self.ball_color = ball_color

    def build_ball(self):
        ball = pygame.draw.circle(screen, ball_color, [self.circle_x1, self.circle_y1], self.circle_dia, 0)


# ------------------------------------------ #

# Class to build stick
class Stick:
    def __init__(self, stick_color, stick_x1, stick_y1, stick_x2, stick_y2, stick_width, angle, stick_turn):
        self.stick_color = stick_color
        self.stick_x1 = stick_x1
        self.stick_y1 = stick_y1
        self.stick_x2 = stick_x2
        self.stick_y2 = stick_y2
        self.stick_width = stick_width
        self.angle = angle
        self.stick_turn = stick_turn

    def build_stick(self):
        stick = pygame.draw.line(screen, self.stick_color, (self.stick_x1, self.stick_y1),
                                 (self.stick_x2, self.stick_y2), self.stick_width)

    def turning_stick(self, angle_value, length):
        rotated_end_x = self.stick_x1 + (length * math.sin(angle_value))
        rotated_end_y = self.stick_y1 - (length * math.cos(angle_value))

        return rotated_end_x, rotated_end_y


# ------------------------------------------ #

# Function to display score
def display_score():
    score_surf = test_font.render(f"SCORE: {SCORE}", False, (0, 0, 0))
    score_rect = score_surf.get_rect(topleft=(20, 20))
    screen.blit(score_surf, score_rect)

# ----------------------------------------- #

def perfect_zone(rectangle):
    zone_x = rectangle.rect_X + (rectangle.width // 2) - 1
    return pygame.Rect(zone_x, rectangle.rect_Y, 8, 10)

def draw_perfect_zone(rectangle):
    zone = perfect_zone(rectangle)
    pygame.draw.rect(screen, (220, 0, 0), zone, 0)

def move_parallax(step):
    global background_offset, cloud_offset
    background_offset += step
    cloud_offset += step * 0.6

def draw_background():
    environment = BACKGROUND_STATES[environment_index]
    screen.fill(environment["sky"])

    sun_x = int((550 + background_offset * 0.2) % (width + 200) - 100)
    sun_y = 110
    moon_x = int((550 + background_offset * 0.2) % (width + 200) - 100)
    moon_y = 120
    if environment["name"] in ("Morning", "Afternoon", "Evening"):
        sun_color = "#ffe8a3" if environment["name"] == "Morning" else "#ffd36a"
        pygame.draw.circle(screen, sun_color, (sun_x, sun_y), 35, 0)
    if environment["name"] == "Night":
        pygame.draw.circle(screen, "#d6d6d6", (moon_x, moon_y), 28, 0)
        pygame.draw.circle(screen, environment["sky"], (moon_x + 10, moon_y - 6), 20, 0)

    for x, y, radius in BACKGROUND_CLOUDS:
        cloud_x = int((x + cloud_offset) % (width + 200) - 100)
        pygame.draw.circle(screen, environment["cloud"], (cloud_x, y), radius, 0)

    city_y = 750
    pygame.draw.rect(screen, environment["city"], [0, city_y, width, 80], 0)
    for building_x, building_width, building_height in BACKGROUND_BUILDINGS:
        building_pos_x = int((building_x + background_offset * 0.4) % (width + 200) - 100)
        building_pos_y = city_y - building_height
        pygame.draw.rect(
            screen,
            environment["building"],
            pygame.Rect(building_pos_x, building_pos_y, building_width, building_height),
            0,
        )

# Function to display Intro Insructions
def intro_instruction():
    game_name_surf = test_font.render(f"STICK HERO", False, (0, 0, 0))
    game_name_rect = game_name_surf.get_rect(center=(width/2, (height/2)-30))
    screen.blit(game_name_surf, game_name_rect)

    intro_surf_1 = test_font.render(f"PRESS 'S' TO START", False, (0, 0, 0))
    intro_rect_1 = intro_surf_1.get_rect(center=(width / 2, height / 2))
    screen.blit(intro_surf_1, intro_rect_1)

    intro_surf_2 = test_font.render(f"PRESS 'SPACE' TO STICK UP", False, (0, 0, 0))
    intro_rect_2 = intro_surf_2.get_rect(center=(width / 2, (height / 2)+30))
    screen.blit(intro_surf_2, intro_rect_2)

# ----------------------------------------- #

# Function to show gameover screen
def game_over_screen():
    game_over_surf_1 = test_font.render(f"GAME OVER", False, (0, 0, 0))
    game_over_rect_1 = game_over_surf_1.get_rect(center=(width / 2, (height / 2) - 50))
    screen.blit(game_over_surf_1, game_over_rect_1)

    game_over_surf_2 = test_font.render(f"YOUR SCORE : {SCORE}", False, (0, 0, 0))
    game_over_rect_2 = game_over_surf_2.get_rect(center=(width / 2, (height / 2)))
    screen.blit(game_over_surf_2, game_over_rect_2)

    game_over_surf_3 = test_font.render(f"PRESS R TO RESTART", False, (0, 0, 0))
    game_over_rect_3 = game_over_surf_1.get_rect(center=(width / 2.8, (height / 2) + 50))
    screen.blit(game_over_surf_3, game_over_rect_3)

# Creating instances from classes

rectangle_1 = Rectangle(rect_height, rect_width, rect_x, rect_y)
rectangle_2 = Rectangle(rect_height, random_width, random_x, rect_y)
gen_random_number = RandomNumber()
ball = Ball(circle_x1, circle_y1, circle_dia, ball_color)
stick = Stick(stick_color, stick_x1, stick_y1, stick_x2, stick_y2, stick_width, angle, stick_turn)


# ----------------------------- #
def draw_window():
    clock.tick(FPS)

    draw_background()
    rectangle_1.build_rectangle()
    rectangle_2.build_rectangle()
    draw_perfect_zone(rectangle_1)
    draw_perfect_zone(rectangle_2)
    ball.build_ball()
    stick.build_stick()
    display_score()

    if not game_on:
        intro_instruction()

    if game_over:
        game_over_screen()

    # pygame.display.update()


def reset_game():
    global game_on, count, player_turn, SCORE, game_over
    global stick_turn, ball_forward, rewind, player_1, player_2
    global environment_index, background_offset, cloud_offset, angle, stick_length
    global last_key

    random_x = gen_random_number.random_x_build()
    random_width = gen_random_number.random_width_build()

    rectangle_1.rect_X = rect_x
    rectangle_1.rect_Y = rect_y
    rectangle_1.width = rect_width
    rectangle_1.height = rect_height

    rectangle_2.rect_X = random_x
    rectangle_2.rect_Y = rect_y
    rectangle_2.width = random_width
    rectangle_2.height = rect_height

    stick.stick_x1 = rect_width
    stick.stick_y1 = height - rect_height
    stick.stick_x2 = rect_width
    stick.stick_y2 = height - rect_height
    stick_length = 0
    angle = 0

    ball.circle_x1 = rect_width - 15
    ball.circle_y1 = height - rect_height - 15

    environment_index = 0
    background_offset = 0.0
    cloud_offset = 0.0

    stick_turn = False
    ball_forward = False
    rewind = False
    player_1 = True
    player_2 = False
    last_key = None
    game_on = True
    count = False
    player_turn = 0
    SCORE = 0
    game_over = False


while True:
    for event in pygame.event.get():
        # Event to QUIT the game
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        if event.type == pygame.KEYDOWN:
            last_key = event.key
            # Event to catch if 'S' is pressed
            if event.key == pygame.K_s and game_on == False:
                random_x = gen_random_number.random_x_build()
                random_width = gen_random_number.random_width_build()
                rectangle_2.rect_X, rectangle_2.width = random_x, random_width
                print(f"Random X: {random_x}, Random width: {random_width}")
                game_on = True
            if event.key == pygame.K_r and game_over:
                reset_game()

        if event.type == pygame.KEYUP:
            last_key = None
            # stick_turn = True
            if event.key == pygame.K_SPACE:
                stick_turn = True
                stick_length = stick.stick_y1 - stick.stick_y2


    if game_on:
        # print(last_key)
        if last_key == pygame.K_SPACE:
            stick.stick_y2 -= 1
        if last_key == None and stick_turn == True:
            if angle < math.pi / 2:
                angle += angular_velocity
                stick.stick_x2, stick.stick_y2 = stick.turning_stick(angle, stick_length)

            if angle >= math.pi / 2:
                stick.stick_x2 = stick.stick_x1 + stick_length
                stick.stick_y2 = stick.stick_y1
                ball_forward = True

        if ball_forward and rewind == False:
            # ------------ Logical problem exist ------------ #
                if rectangle_2.rect_X > 0:
                    if rectangle_2.rect_X <= stick.stick_x2 <= rectangle_2.rect_X + rectangle_2.width:
                        if ball.circle_x1 <= rectangle_2.rect_X + rectangle_2.width - 15:
                            ball.circle_x1 += 1
                            move_parallax(-0.3)
                            if ball.circle_x1 >= rectangle_2.rect_X + rectangle_2.width - 15:
                                ball_forward = False
                                rewind = True
                                SCORE += 1
                                if perfect_zone(rectangle_2).collidepoint(stick.stick_x2, stick.stick_y2):
                                    SCORE += 1
                                environment_index = (SCORE // 10) % len(BACKGROUND_STATES)
                                stick_length = 0
                                stick_turn = False
                                stick.stick_x2 = stick.stick_x1
                                stick.stick_y2 = stick.stick_y1
                    else:
                        if stick.stick_y2 >= stick_y1 and ball.circle_x1 < stick.stick_x2 + 5:
                            ball.circle_x1 += 1
                            move_parallax(-0.3)
                        if ball.circle_x1 >= stick.stick_x2 + 5 and ball.circle_y1 < height + 10:
                            ball.circle_y1 += 1
                        if ball.circle_y1 == height + 10:
                            game_over = True
                            # game_on = False

                if rectangle_1.rect_X > 0:
                    if rectangle_1.rect_X <= stick.stick_x2 <= rectangle_1.rect_X + rectangle_1.width:
                        if ball.circle_x1 <= rectangle_1.rect_X + rectangle_1.width - 15:
                            ball.circle_x1 += 1
                            move_parallax(-0.3)
                            if ball.circle_x1 >= rectangle_1.rect_X + rectangle_1.width - 15:
                                ball_forward = False
                                rewind = True
                                SCORE += 1
                                if perfect_zone(rectangle_1).collidepoint(stick.stick_x2, stick.stick_y2):
                                    SCORE += 1
                                environment_index = (SCORE // 10) % len(BACKGROUND_STATES)
                                stick_length = 0
                                stick_turn = False
                                stick.stick_x2 = stick.stick_x1
                                stick.stick_y2 = stick.stick_y1
                    else:
                        if stick.stick_y2 >= stick_y1 and ball.circle_x1 < stick.stick_x2 + 5:
                            ball.circle_x1 += 1
                            move_parallax(-0.3)
                        if ball.circle_x1 >= stick.stick_x2 + 5 and ball.circle_y1 < height + 10:
                            ball.circle_y1 += 1
                        if ball.circle_y1 == height + 10:
                            game_over = True


        if rewind:
            if rectangle_2.rect_X > 0 and player_1 == True:
                rectangle_1.rect_X -= 1
                ball.circle_x1 -= 1
                # stick.stick_x1 = rectangle_2.width
                # stick.stick_x2 = rectangle_2.width
                stick.stick_y2 = stick_y1
                rectangle_2.rect_X -= 1

                stick.stick_x1 = rectangle_1.width
                stick.stick_y1 = 600
                stick.stick_x2 = rectangle_1.width
                stick.stick_y2 = 600

            if rectangle_2.rect_X == 0 and player_1 == True:
                if rectangle_1.rect_X < 0:
                    rectangle_1.rect_X = width + 5
                    random_x = gen_random_number.random_x_build()
                    random_width = gen_random_number.random_width_build()
                    rectangle_1.width = random_width
                    print(f"Random X: {random_x}, Random width: {random_width}")

                    # stick.stick_x1 = -5
                    # stick.stick_y1 = 600
                    # stick.stick_x2 = -5
                    # stick.stick_y2 = 600

                if rectangle_1.rect_X > random_x:
                    rectangle_1.rect_X -= 1

                if rectangle_1.rect_X == random_x:
                    stick.stick_x1 = rectangle_2.width
                    stick.stick_x2 = rectangle_2.width
                    angle = 0
                    stick_length = 0
                    rewind = False
                    ball_forward = False
                    stick_turn = False
                    player_1 = False
                    player_2 = True
                    rotated_end_y = 0
                    # print(f"Stick length: {stick_length}, LDR:{lower_distance_between_rect}, UDR:{upper_distance_between_rect}")
                    print(f"Player-1: {rectangle_1.rect_X, rectangle_2.rect_X, rectangle_2.width, stick.stick_x1}")

            if rectangle_1.rect_X > 0 and player_2 == True:
                rectangle_2.rect_X -= 1
                ball.circle_x1 -= 1
                # stick.stick_x1 = 0
                # stick.stick_x2 = 0
                stick.stick_y2 = stick_y1
                rectangle_1.rect_X -= 1

                stick.stick_x1 = rectangle_2.width
                stick.stick_y1 = 600
                stick.stick_x2 = rectangle_2.width
                stick.stick_y2 = 600

            if rectangle_1.rect_X == 0 and player_2 == True:
                if rectangle_2.rect_X < 0:
                    rectangle_2.rect_X = width + 5
                    random_x = gen_random_number.random_x_build()
                    random_width = gen_random_number.random_width_build()
                    rectangle_2.width = random_width
                    print(f"Random X: {random_x}, Random width: {random_width}")

                if rectangle_2.rect_X > random_x:
                    rectangle_2.rect_X -= 1

                if rectangle_2.rect_X == random_x:
                    stick.stick_x1 = rectangle_1.width
                    stick.stick_x2 = rectangle_1.width
                    angle = 0
                    stick_length = 0
                    rewind = False
                    ball_forward = False
                    stick_turn = False
                    player_1 = True
                    player_2 = False
                    rotated_end_y = 0
                    # print(f"Stick length: {stick_length}, LDR:{lower_distance_between_rect}, UDR:{upper_distance_between_rect}")
                    print(f"Player-2: {rectangle_1.rect_X, rectangle_2.rect_X, rectangle_1.width, stick.stick_x1}")

            # print('rewind work')

    cloud_offset += 0.05
    draw_window()

    pygame.display.update()