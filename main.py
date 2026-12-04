import asyncio
import pygame
import random
import math
from pathlib import Path

pygame.init()
random.seed()

WIDTH = 960
HEIGHT = 720

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Different Sorts")

clock = pygame.time.Clock()
large_font = pygame.font.SysFont(None, 40) 
small_font = pygame.font.SysFont(None, 25)

display = small_font.render("", True, (255, 255, 255)).convert_alpha()
alpha = 255

def rescale_image(image, axis, val):

    temp_image = image

    if axis == "w":
        scale = val/temp_image.get_width()
    elif axis == "h":
        scale = val/temp_image.get_height()
    else:
        raise ValueError("axis must be 'w' or 'h'")

    temp_image = pygame.transform.smoothscale(temp_image, (int(temp_image.get_width() * scale), int(temp_image.get_height() * scale)))

    return temp_image

def set_image(image, axis, val):

    project_folder = Path(__file__).parent
    image_path = str(project_folder / "images" / f"{image}")
    temp_image = pygame.image.load(image_path).convert()
    temp_image = rescale_image(temp_image, axis, val)

    return temp_image

# images

array_display = set_image("array_display.png", "w", 200)
image_1 = set_image("image_1.png", "h", 150)

# end of images

current_list = [i+random.randint(-5, 5) for i in range(25)]
slide = "choose"
scroll = 0
sorts = ["Bubble Sort", "Cocktail Shaker Sort"]
best_case = ["O(n)", "O(n)"]
worst_case = ["O(n^2)", "O(n^2)"]

def draw_lists():

    buffer = 80
    increment = (HEIGHT - 2 * buffer) / (max(current_list) - min(current_list) + 1)

    for i in range(len(current_list)):
        height = math.ceil((current_list[i] - min(current_list) + 1) * increment)
        pygame.draw.rect(screen, (155, 155, 255), (buffer + i * ((WIDTH - 2 * buffer)/len(current_list)), HEIGHT - buffer - height, math.ceil((WIDTH - 2 * buffer)/len(current_list)), height))
    pygame.draw.rect(screen, (255, 255, 255), (buffer - 5, buffer - 5, (WIDTH - 2 * buffer) + 10, (HEIGHT - 2 * buffer) + 10), 5)

def draw_scroll():

    pygame.draw.rect(screen, (255, 255, 255), (WIDTH-20, scroll, 10,60))
    pygame.draw.circle(screen, (255,255,255), (WIDTH-15, scroll), 5)
    pygame.draw.circle(screen, (255,255,255), (WIDTH-15, 60 + scroll), 5)

def draw_rounded_square(x, y, width, height, color, curve):

    pygame.draw.circle(screen, color, (x + curve, y + curve), curve)
    pygame.draw.circle(screen, color, (x + width - curve, y + curve), curve)
    pygame.draw.circle(screen, color, (x + curve, y + height - curve), curve)
    pygame.draw.circle(screen, color, (x + width - curve, y + height - curve), curve)
    pygame.draw.rect(screen, color, (x + curve, y, width - curve * 2, height))
    pygame.draw.rect(screen, color, (x, y + curve, width, height - curve * 2))

def draw_options(r, c):

    global scroll

    for i2 in range(r):

        for i in range(c):

            id = i2 * c + i

            if mouse_hover_rect(20 + i * 220, 20-(scroll-20) + (220*i2), 200, 200):
                draw_rounded_square(20 + i * 220, 20-(scroll-20) + (220*i2), 200, 200, (125, 125, 125), 20)
            else:
                draw_rounded_square(20 + i * 220, 20-(scroll-20) + (220*i2), 200, 200, (100, 100, 100), 20)

            if id < len(sorts):
                display = small_font.render(sorts[id], True, (255, 255, 255)).convert_alpha()
                display.set_alpha(255)
                screen.blit(display,(20 + i * 220 + 10, 20 - (scroll - 20) + (220*  i2) + 10))
                display = small_font.render("Best Case:", True, (255, 255, 255)).convert_alpha()
                screen.blit(display,(20 + i * 220 + 10, 20 - (scroll - 20) + (220*  i2) + 25))
                display = small_font.render(best_case[id], True, (255, 255, 255)).convert_alpha()
                screen.blit(display,(20 + i * 220 + 10, 20 - (scroll - 20) + (220*  i2) + 40))
                display = small_font.render("Worst Case:", True, (255, 255, 255)).convert_alpha()
                screen.blit(display,(20 + i * 220 + 10, 20 - (scroll - 20) + (220*  i2) + 55))
                display = small_font.render(worst_case[id], True, (255, 255, 255)).convert_alpha()
                screen.blit(display,(20 + i * 220 + 10, 20 - (scroll - 20) + (220*  i2) + 70))

def mouse_hover_rect(x, y, width, height):

    mouse_x, mouse_y = pygame.mouse.get_pos()
    if x + width >= mouse_x >= x:
        if y + height >= mouse_y >= y:
            return 1
    return 0

def choose_type():

    global display
    display.set_alpha(255)

    if mouse_hover_rect(WIDTH/2 - 300,(HEIGHT-250)/2, 250, 250):
        draw_rounded_square(WIDTH/2 - 300,(HEIGHT-250)/2, 250, 250, (125, 125, 125), 20)
    else:
        draw_rounded_square(WIDTH/2 - 300,(HEIGHT-250)/2, 250, 250, (100, 100, 100), 20)

    display = large_font.render("Array Sort", True, (255, 255, 255)).convert_alpha()
    screen.blit(display,(WIDTH/2 - 250,(HEIGHT-230)/2))
    display = small_font.render("Sorts into a diagonal array", True, (255, 255, 255)).convert_alpha()
    screen.blit(display, (WIDTH/2 - 280,(HEIGHT-140)/2))
    screen.blit(array_display, (WIDTH/2 - 275,(HEIGHT-80)/2))

    if mouse_hover_rect(WIDTH/2 + 50,(HEIGHT-250)/2, 250, 250):
        draw_rounded_square(WIDTH/2 + 50,(HEIGHT-250)/2, 250, 250, (125, 125, 125), 20)
    else:
        draw_rounded_square(WIDTH/2 + 50,(HEIGHT-250)/2, 250, 250, (100, 100, 100), 20)

    display = large_font.render("Image Sort", True, (255, 255, 255)).convert_alpha()
    screen.blit(display,(WIDTH/2 + 100,(HEIGHT-230)/2))
    display = small_font.render("Slowly sorts each pixel", True, (255, 255, 255)).convert_alpha()
    screen.blit(display, (WIDTH/2 + 80,(HEIGHT-140)/2))
    screen.blit(image_1, (WIDTH/2 + 115,(HEIGHT-80)/2))

async def main():

    global alpha, scroll
    running = True

    while running:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            #if event.type == pygame.KEYDOWN:
                #if event.key == pygame.K_s and drag_id == -1:

        screen.fill((0, 0, 0))

        if slide == "sort":
            draw_lists()

        elif slide == "scroll":
            mouse_x, mouse_y = pygame.mouse.get_pos()

            if mouse_x >= WIDTH - 35 and pygame.mouse.get_pressed()[0]:
                scroll = mouse_y - 30
            if scroll < 20:
                scroll = 20
            elif scroll > 640:
                scroll = 640

            draw_rounded_square(WIDTH-23, 12, 16,HEIGHT-24,(155,155,155), 8)
            draw_scroll()
            draw_options(1, 2)

        elif slide == "choose":
            choose_type()

        alpha -= 1
        if alpha < 0:
            alpha = 0
        display.set_alpha(alpha)

        pygame.display.flip()
        clock.tick(60)
        await asyncio.sleep(0)

asyncio.run(main())