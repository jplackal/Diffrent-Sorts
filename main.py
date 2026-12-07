import asyncio
import pygame
import random
import math
from pathlib import Path
import copy
import sys

pygame.init()
random.seed()
sys.setrecursionlimit(1500)

WIDTH = 960
HEIGHT = 720

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Different Sorts")

clock = pygame.time.Clock()
large_font = pygame.font.SysFont(None, 40)
small_font = pygame.font.SysFont(None, 25)

display = small_font.render("", True, (255, 255, 255)).convert_alpha()
alpha = 255
sort = None
type = None
click = 0
count = 500
temp1 = 0
temp2 = 0
temp3 = 0
checking = 0
check_id = 0
paused = 0
fps = 600
skip = 50
image = 0
images = ["Self Portrait"]
people = ["Vincent van Gogh"]
image_data = []
image_columns = 0
image_rows = 0
image_size = 10
image_offset_x = 0
image_offset_y = 0
left_bound = 0
right_bound = 0
direction = 1
pass_swapped = 0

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
    temp_image = pygame.image.load(image_path).convert_alpha()
    temp_image = rescale_image(temp_image, axis, val)

    return temp_image

def draw_image(image, coord):

    global image_1

    if image == "Bubble Sort":
        screen.blit(bubble_sort, coord)

    if image == "Cocktail Shaker Sort":
        screen.blit(cocktail_sort, coord)

    if image == "Selection Sort":
        screen.blit(selection_sort_image, coord)

    if image == "Self Portrait":
        temp = rescale_image(image_1, "h", 125)
        screen.blit(temp, coord)

def download_image(image):

    global image_data, image_columns, image_rows, image_size, image_offset_x, image_offset_y, current_list, fade

    image_size = 20
    image = rescale_image(image, "h", HEIGHT - 160)

    width = ((image.get_width()+image_size-1)//image_size)*image_size
    height = ((image.get_height()+image_size-1)//image_size)*image_size

    padded_image = pygame.Surface((width,height),pygame.SRCALPHA)
    padded_image.blit(image,(0,0))

    image_columns = width//image_size
    image_rows = height//image_size
    image_offset_x = (WIDTH-width)//2
    image_offset_y = (HEIGHT-height)//2

    image_data = []

    for y in range(0,height,image_size):
        for x in range(0,width,image_size):
            section = pygame.Surface((image_size,image_size),pygame.SRCALPHA)
            section.blit(padded_image,(0,0),(x,y,image_size,image_size))
            image_data.append(section)

    current_list = [i for i in range(len(image_data))]
    current_list = shuffle(current_list)
    fade = [0 for i in range(len(current_list))]

def reset_sort():

    global temp1, temp2, temp3, checking, check_id, left_bound, right_bound, direction, pass_swapped

    temp1 = 0
    temp2 = 0
    temp3 = 0
    checking = 0
    check_id = 0
    left_bound = 0
    right_bound = len(current_list)-1
    direction = 1
    pass_swapped = 0

def draw_images_sort():

    global display, slide, paused, current_list, click, checking, temp1, temp2, temp3, image, image_1

    mouse_x, mouse_y = pygame.mouse.get_pos()
    dist = ((mouse_x - WIDTH/2)**2 + (mouse_y - (HEIGHT - 35))**2)
    pygame.draw.circle(screen, (55,55,55), (WIDTH/2, HEIGHT - 35), 30)

    if dist < 30**2:
        pygame.draw.circle(screen, (100,100,100), (WIDTH/2, HEIGHT - 35), 30)
        if click == "click":
            if paused == 0:
                paused = 1
            else:
                paused = 0
            reset_sort()

    if paused == 1:
        pygame.draw.polygon(screen, (255,255,255), ((WIDTH/2-10, HEIGHT - 55), (WIDTH/2-10, HEIGHT - 15), (WIDTH/2+15, HEIGHT - 35)))
    else:
        pygame.draw.rect(screen, (255,255,255),(WIDTH/2-10, HEIGHT - 55, 20, 5))
        pygame.draw.rect(screen, (255,255,255),(WIDTH/2-10, HEIGHT - 25, 20, 5))

    dist = ((mouse_x - WIDTH/2 - 65)**2 + (mouse_y - (HEIGHT - 35))**2)
    pygame.draw.circle(screen, (55,55,55), (WIDTH/2 + 65, HEIGHT - 35), 30)

    if dist < 30**2:
        pygame.draw.circle(screen, (100,100,100), (WIDTH/2 + 65, HEIGHT - 35), 30)
        if click == "click":
            paused = 1
            current_list = shuffle(current_list)
            fade = [0 for i in range(len(current_list))]
            reset_sort()

    if mouse_hover_rect(20, 20, 60, 40):
        pygame.draw.polygon(screen, (255, 255, 255), ((40, 20), (20, 40), (40, 60), (40, 50), (80, 50), (80, 30), (40, 30)))
        if click == "click":
            slide = "choose"
    else:
        pygame.draw.polygon(screen, (155, 155, 155), ((40, 20), (20, 40), (40, 60), (40, 50), (80, 50), (80, 30), (40, 30)))

    display = large_font.render(sort, True, (255, 255, 255)).convert_alpha()
    screen.blit(display, ((WIDTH - display.get_width())/2 , 20))

    for i in range(len(current_list)):
        x = image_offset_x + (i%image_columns)*image_size
        y = image_offset_y + (i//image_columns)*image_size
        screen.blit(image_data[current_list[i]],(x,y))

    pygame.draw.rect(screen,(255,255,255),(image_offset_x-5,image_offset_y-5,image_columns*image_size+10,image_rows*image_size+10),5)

def draw_lists():

    global display, slide, paused, current_list, click, checking, temp1, temp2, temp3, fade

    mouse_x, mouse_y = pygame.mouse.get_pos()
    dist = ((mouse_x - WIDTH/2)**2 + (mouse_y - (HEIGHT - 35))**2)
    pygame.draw.circle(screen, (55,55,55), (WIDTH/2, HEIGHT - 35), 30)

    if dist < 30**2:
        pygame.draw.circle(screen, (100,100,100), (WIDTH/2, HEIGHT - 35), 30)
        if click == "click":
            if paused == 0:
                paused = 1
            else:
                paused = 0
            reset_sort()

    if paused == 1:
        pygame.draw.polygon(screen, (255,255,255), ((WIDTH/2-10, HEIGHT - 55), (WIDTH/2-10, HEIGHT - 15), (WIDTH/2+15, HEIGHT - 35)))
    else:
        pygame.draw.rect(screen, (255,255,255),(WIDTH/2-10, HEIGHT - 55, 20, 5))
        pygame.draw.rect(screen, (255,255,255),(WIDTH/2-10, HEIGHT - 25, 20, 5))

    dist = ((mouse_x - WIDTH/2 - 65)**2 + (mouse_y - (HEIGHT - 35))**2)
    pygame.draw.circle(screen, (55,55,55), (WIDTH/2 + 65, HEIGHT - 35), 30)

    if dist < 30**2:
        pygame.draw.circle(screen, (100,100,100), (WIDTH/2 + 65, HEIGHT - 35), 30)
        if click == "click":
            paused = 1
            current_list = shuffle(current_list)
            fade = [0 for i in range(len(current_list))]
            reset_sort()

    if mouse_hover_rect(20, 20, 60, 40):
        pygame.draw.polygon(screen, (255, 255, 255), ((40, 20), (20, 40), (40, 60), (40, 50), (80, 50), (80, 30), (40, 30)))
        if click == "click":
            slide = "choose"
    else:
        pygame.draw.polygon(screen, (155, 155, 155), ((40, 20), (20, 40), (40, 60), (40, 50), (80, 50), (80, 30), (40, 30)))

    buffer = 80
    increment = (HEIGHT - 2 * buffer) / (max(current_list) - min(current_list) + 1)

    display = large_font.render(sort, True, (255, 255, 255)).convert_alpha()
    screen.blit(display, ((WIDTH - display.get_width())/2 , 20))

    for i in range(len(current_list)):
        height = math.ceil((current_list[i] - min(current_list) + 1) * increment)
        pygame.draw.rect(screen, (155 + fade[i], 155 + fade[i], 255), (buffer + i * ((WIDTH - 2 * buffer)/len(current_list)), HEIGHT - buffer - height, math.ceil((WIDTH - 2 * buffer)/len(current_list)), height))

    pygame.draw.rect(screen, (255, 255, 255), (buffer - 5, buffer - 5, (WIDTH - 2 * buffer) + 10, (HEIGHT - 2 * buffer) + 10), 5)

def setup_click():

    global click

    if pygame.mouse.get_pressed()[0]:
        if click == 0:
            click = "click"
        else:
            click = 1
    else:
        click = 0

def shuffle(list):

    choices = [i for i in range(len(list))]
    new_list = []

    for i in list:
        i = random.randint(0, len(choices) - 1)
        new_list.append(list[choices[i]])
        choices.pop(i)

    return new_list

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

def shallow_check(list):

    sorted = 1

    for i in range(len(list)):
        if i != len(list) - 1:
            if list[i] > list[i + 1]:
                sorted = 0

    return sorted

def deep_check():

    global check_id, fade, paused, checking

    fade[check_id] = 100
    check_id += 1

    if check_id >= len(fade):
        check_id = len(fade) - 1
        paused = 1
        checking = 0

def bubble_sort_tick():

    global temp1, temp2, fade, checking, check_id

    if len(current_list) < 2:
        checking = 1
        return

    if current_list[temp1] > current_list[temp1 + 1]:
        current_list[temp1 + 1], current_list[temp1] = current_list[temp1], current_list[temp1 + 1]
        fade[temp1 + 1] = 100
        temp2 = 1

    temp1 += 1

    if temp1 >= len(current_list)-1:
        if temp2 == 0:
            checking = 1
            check_id = 0
        else:
            temp1 = 0
            temp2 = 0

def draw_options(r, c):

    global scroll, slide, sort, click, paused, current_list, fade

    for i2 in range(r):
        for i in range(c):

            id = i2 * c + i

            if mouse_hover_rect(20 + i * 220, 20-(scroll-20) + (220*i2), 200, 200):
                draw_rounded_square(20 + i * 220, 20-(scroll-20) + (220*i2), 200, 200, (125, 125, 125), 20)

                if click == "click" and id < len(sorts):
                    sort = str(copy.deepcopy(sorts[id]))
                    slide = "choose"

            else:
                draw_rounded_square(20 + i * 220, 20-(scroll-20) + (220*i2), 200, 200, (100, 100, 100), 20)

            if id < len(sorts):
                display = small_font.render(sorts[id], True, (255, 255, 255)).convert_alpha()
                screen.blit(display,(20 + i * 220 + 10, 20 - (scroll - 20) + (220*i2) + 10))
                display = small_font.render("Best Case:", True, (255, 255, 255)).convert_alpha()
                screen.blit(display,(20 + i * 220 + 10, 20 - (scroll - 20) + (220*i2) + 25))
                display = small_font.render(best_case[id], True, (255, 255, 255)).convert_alpha()
                screen.blit(display,(20 + i * 220 + 10, 20 - (scroll - 20) + (220*i2) + 40))
                display = small_font.render("Worst Case:", True, (255, 255, 255)).convert_alpha()
                screen.blit(display,(20 + i * 220 + 10, 20 - (scroll - 20) + (220*i2) + 55))
                display = small_font.render(worst_case[id], True, (255, 255, 255)).convert_alpha()
                screen.blit(display,(20 + i * 220 + 10, 20 - (scroll - 20) + (220*i2) + 70))
                draw_image(sorts[id], (20 + i * 220 + 25, 20 - (scroll - 20) + (220*i2) + 90))

def draw_image_options(r, c):

    global scroll, slide, sort, click, image, type, images, paused

    for i2 in range(r):
        for i in range(c):

            id = i2 * c + i

            if mouse_hover_rect(20 + i * 220, 20-(scroll-20) + (220*i2), 200, 200):
                draw_rounded_square(20 + i * 220, 20-(scroll-20) + (220*i2), 200, 200, (125, 125, 125), 20)

                if click == "click" and id < len(images):
                    image = id
                    download_image(image_1)
                    reset_sort()
                    paused = 1
                    slide = "sort"
                    type = "Image"

            else:
                draw_rounded_square(20 + i * 220, 20-(scroll-20) + (220*i2), 200, 200, (100, 100, 100), 20)

            if id < len(images):
                display = large_font.render(images[id], True, (255, 255, 255)).convert_alpha()
                screen.blit(display,(20 + i * 220 + 100 - (display.get_width()/2), 20 - (scroll - 20) + (220*i2) + 25))
                draw_image(images[id], ((20 + i * 220) + 50, 20 - (scroll - 20) + (220*i2) + 60))

def mouse_hover_rect(x, y, width, height):

    mouse_x, mouse_y = pygame.mouse.get_pos()

    if x + width >= mouse_x >= x:
        if y + height >= mouse_y >= y:
            return 1

    return 0

def fade_list():

    global fade

    for id, i in enumerate(fade):
        i -= 5

        if i < 0:
            i = 0

        fade[id] = i

def cocktail_tick():

    global temp1, temp2, fade, checking, check_id, left_bound, right_bound, direction, pass_swapped

    if len(current_list) < 2:
        checking = 1
        return

    if direction == 1:
        if current_list[temp1] > current_list[temp1+1]:
            current_list[temp1], current_list[temp1+1] = current_list[temp1+1], current_list[temp1]
            fade[temp1+1] = 100
            pass_swapped = 1

        temp1 += 1

        if temp1 >= right_bound:
            if pass_swapped == 0:
                checking = 1
                check_id = 0
            else:
                right_bound -= 1
                if left_bound >= right_bound:
                    checking = 1
                    check_id = 0
                else:
                    direction = -1
                    temp1 = right_bound-1
                    pass_swapped = 0

    else:
        if current_list[temp1] > current_list[temp1+1]:
            current_list[temp1], current_list[temp1+1] = current_list[temp1+1], current_list[temp1]
            fade[temp1] = 100
            pass_swapped = 1

        temp1 -= 1

        if temp1 < left_bound:
            if pass_swapped == 0:
                checking = 1
                check_id = 0
            else:
                left_bound += 1
                if left_bound >= right_bound:
                    checking = 1
                    check_id = 0
                else:
                    direction = 1
                    temp1 = left_bound
                    pass_swapped = 0

def selection_sort_tick():

    global temp1, temp2, temp3, current_list, checking, check_id

    if len(current_list) < 2:
        checking = 1
        return

    if temp2 == 0:
        temp2 = len(current_list)-1
        temp3 = 0
        temp1 = 0

    temp1 += 1

    if current_list[temp1] > current_list[temp3]:
        temp3 = temp1

    fade[temp1] = 100

    if temp1 == temp2:
        current_list[temp2], current_list[temp3] = current_list[temp3], current_list[temp2]
        fade[temp2] = 100
        temp2 -= 1
        temp1 = 0
        temp3 = 0

        if temp2 == 0:
            checking = 1
            check_id = 0

def choose_type():

    global display, sort, slide, type, click, current_list, fade, paused, image_1

    image_1 = rescale_image(image_1, "h", 150)

    if mouse_hover_rect(20, 20, 60, 40):
        pygame.draw.polygon(screen, (255, 255, 255), ((40, 20), (20, 40), (40, 60), (40, 50), (80, 50), (80, 30), (40, 30)))

        if click == "click":
            slide = "scroll"
            sort = None

    else:
        pygame.draw.polygon(screen, (155, 155, 155), ((40, 20), (20, 40), (40, 60), (40, 50), (80, 50), (80, 30), (40, 30)))

    display = large_font.render(sort, True, (255, 255, 255)).convert_alpha()
    screen.blit(display, ((WIDTH - display.get_width())/2 , 20))

    if mouse_hover_rect(WIDTH/2 - 300,(HEIGHT-250)/2, 250, 250):
        draw_rounded_square(WIDTH/2 - 300,(HEIGHT-250)/2, 250, 250, (125, 125, 125), 20)

        if click == "click":
            slide = "sort"
            type = "Array"
            current_list = [i for i in range(count)]
            fade = [0 for i in range(count)]
            reset_sort()
            paused = 1

    else:
        draw_rounded_square(WIDTH/2 - 300,(HEIGHT-250)/2, 250, 250, (100, 100, 100), 20)

    display = large_font.render("Array Sort", True, (255, 255, 255)).convert_alpha()
    screen.blit(display,(WIDTH/2 - 250,(HEIGHT-230)/2))
    display = small_font.render("Sorts into a diagonal array", True, (255, 255, 255)).convert_alpha()
    screen.blit(display, (WIDTH/2 - 280,(HEIGHT-140)/2))
    screen.blit(array_display, (WIDTH/2 - 275,(HEIGHT-80)/2))

    if mouse_hover_rect(WIDTH/2 + 50,(HEIGHT-250)/2, 250, 250):
        draw_rounded_square(WIDTH/2 + 50,(HEIGHT-250)/2, 250, 250, (125, 125, 125), 20)

        if click == "click":
            slide = "image_scroll"
            type = "Image"
            paused = 1

    else:
        draw_rounded_square(WIDTH/2 + 50,(HEIGHT-250)/2, 250, 250, (100, 100, 100), 20)

    display = large_font.render("Image Sort", True, (255, 255, 255)).convert_alpha()
    screen.blit(display,(WIDTH/2 + 100,(HEIGHT-230)/2))
    display = small_font.render("Slowly sorts each pixel", True, (255, 255, 255)).convert_alpha()
    screen.blit(display, (WIDTH/2 + 80,(HEIGHT-140)/2))
    screen.blit(image_1, (WIDTH/2 + 115,(HEIGHT-80)/2))

def run_sort():

    if sort == "Bubble Sort":
        bubble_sort_tick()
    elif sort == "Cocktail Shaker Sort":
        cocktail_tick()
    elif sort == "Selection Sort":
        selection_sort_tick()

async def main():

    global alpha, scroll, fps, paused, fade

    running = True

    while running:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill((0, 0, 0))
        setup_click()

        if slide == "sort":

            if type == "Array":
                draw_lists()
            elif type == "Image":
                draw_images_sort()

            for i in range(skip):
                if paused == 0 and not checking:
                    run_sort()
                    fade_list()

            if checking == 1:
                deep_check()

            fade_list()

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
            draw_options(1, 3)

        elif slide == "choose":
            choose_type()

        elif slide == "image_scroll":

            mouse_x, mouse_y = pygame.mouse.get_pos()

            if mouse_x >= WIDTH - 35 and pygame.mouse.get_pressed()[0]:
                scroll = mouse_y - 30

            if scroll < 20:
                scroll = 20
            elif scroll > 640:
                scroll = 640

            draw_rounded_square(WIDTH-23, 12, 16,HEIGHT-24,(155,155,155), 8)
            draw_scroll()
            draw_image_options(1, 1)

        alpha -= 1

        if alpha < 0:
            alpha = 0

        display.set_alpha(alpha)

        pygame.display.flip()
        clock.tick(fps)
        await asyncio.sleep(0)

    pygame.quit()

array_display = set_image("array_display.png", "w", 200)
image_1 = set_image("image_1.png", "h", 150)
bubble_sort = set_image("bubble.png", "h", 100)
cocktail_sort = set_image("cocktail.png", "h", 100)
selection_sort_image = set_image("selection_sort.png", "h", 100)

current_list = [i for i in range(count)]
fade = [0 for i in range(count)]
slide = "scroll"
scroll = 20
sorts = ["Bubble Sort", "Cocktail Shaker Sort", "Selection Sort"]
best_case = ["O(n)", "O(n)", "O(n^2)"]
worst_case = ["O(n^2)", "O(n^2)", "O(n^2)"]

asyncio.run(main())