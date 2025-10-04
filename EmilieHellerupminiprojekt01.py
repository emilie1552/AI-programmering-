import pygame
import math
from datetime import datetime

# -setup -
pygame.init()
screen_size = (640, 480)
screen = pygame.display.set_mode(screen_size)
screen.fill((255, 255, 255))
inner_circle_color = (0, 96, 57)
outer_circle_color = (192, 192, 192)
clock = pygame.time.Clock()

# center and sizes
center_x = screen_size[0] // 2
center_y = screen_size[1] // 2
radius = 180
outer_offset= 18

# values for smaller circles
hours_at_uni = 253
tears_cried = 95

# fonts
label_font = pygame.font.SysFont("garamond", 14)
value_font = pygame.font.SysFont("garamond", 18, bold=True)
brand_font = pygame.font.SysFont("garamond", 26, bold=True)


# - loop -
run_flag = True
while run_flag is True:
 
# 1) SIMPLE CLOCK 

    # outer circle
    pygame.draw.circle(screen, outer_circle_color, (center_x, center_y), radius + outer_offset, 0)
    pygame.draw.circle(screen, outer_circle_color, (center_x, center_y), radius + outer_offset, 2)

    #inner circle
    pygame.draw.circle(screen, inner_circle_color, (center_x, center_y), radius, 0)
    pygame.draw.circle(screen, (255,255,255), (center_x, center_y), radius, 2)

    # hour tick marks 
    for i in range(12):
        angle_deg = i * 30 - 90
        angle_rad = math.radians(angle_deg)

        # longer ticks at 12, 3, 6, 9
        if i % 3 == 0:
            tick_len = 18
            tick_w = 3
        else:
            tick_len = 12
            tick_w = 2

        x_outer = center_x + radius * math.cos(angle_rad)
        y_outer = center_y + radius * math.sin(angle_rad)
        x_inner = center_x + (radius - tick_len) * math.cos(angle_rad)
        y_inner = center_y + (radius - tick_len) * math.sin(angle_rad)

        pygame.draw.line(
            screen, (255, 255, 255),
            (int(x_inner), int(y_inner)),
            (int(x_outer), int(y_outer)),
            tick_w)

    
    # animated hands 
    now = datetime.now()
    s = now.second 
    m = now.minute 
    h = (now.hour % 12) 

    sec_angle = math.radians(s * 6 - 90)
    min_angle = math.radians(m * 6 - 90)
    hour_angle = math.radians(h * 30 - 90)
    

    # hand endpoints
    sec_end = (center_x + int(radius * 0.88 * math.cos(sec_angle)),
               center_y + int(radius * 0.88 * math.sin(sec_angle)))
    min_end = (center_x + int(radius * 0.75 * math.cos(min_angle)),
               center_y + int(radius * 0.75 * math.sin(min_angle)))
    hour_end = (center_x + int(radius * 0.55 * math.cos(hour_angle)),
               center_y + int(radius * 0.55 * math.sin(hour_angle)))

    # draw hands 
    pygame.draw.line(screen, (0, 0, 0), (center_x, center_y), hour_end, 5)
    pygame.draw.line(screen, (0, 0, 0), (center_x, center_y), min_end, 3)
    pygame.draw.line(screen, (0, 0, 0), (center_x, center_y), sec_end, 2)
    pygame.draw.circle(screen, (0, 0, 0), (center_x, center_y), 4)  

    #2) Add-ons

    # brand text
    brand_surf1 = brand_font.render("DAKI", True, (163, 126, 44))
    brand_surf2 = value_font.render("design", True, (163, 126, 44))

    brand_rect1 = brand_surf1.get_rect(center=(center_x, center_y - int(radius * 0.55) - 15))
    brand_rect2 = brand_surf2.get_rect(center=(center_x, center_y - int(radius * 0.55) + 15))

    screen.blit(brand_surf1, brand_rect1)
    screen.blit(brand_surf2, brand_rect2)

    # triangle at 12 o'clock 
    tri_top = (center_x, center_y - radius + 15)
    tri_left = (center_x - 10, center_y - radius + 25)
    tri_right = (center_x + 10, center_y - radius + 25)
    pygame.draw.polygon(screen, (192, 192, 192), [tri_left, tri_top, tri_right], 0)

    # smaller circles
    sub_r = 40
    date_pos = (center_x, center_y + 10)         # middle
    uni_pos = (center_x - 90, center_y + 50)     # left
    tears_pos = (center_x + 90, center_y + 50)   # right

    pygame.draw.circle(screen, (255, 255, 255), date_pos, sub_r, 2)
    pygame.draw.circle(screen, (255, 255, 255), uni_pos, sub_r, 2)
    pygame.draw.circle(screen, (255, 255, 255), tears_pos, sub_r, 2)

     # labels
    date_label = label_font.render("DATE", True, (163, 126, 44))
    date_label_rect = date_label.get_rect(center=(date_pos[0], date_pos[1] + sub_r + 18))
    screen.blit(date_label, date_label_rect)

    uni_label = label_font.render("HOURS AT UNI", True, (163, 126, 44))
    uni_label_rect = uni_label.get_rect(center=(uni_pos[0], uni_pos[1] + sub_r + 18))
    screen.blit(uni_label, uni_label_rect)

    tears_label = label_font.render("TEARS CRIED", True, (163, 126, 44))
    tears_label_rect = tears_label.get_rect(center=(tears_pos[0], tears_pos[1] + sub_r + 18))
    screen.blit(tears_label, tears_label_rect)

    # changeable values 
    uni_val_surf = value_font.render(str(int(hours_at_uni)), True, (163, 126, 44))
    uni_val_rect = uni_val_surf.get_rect(center=uni_pos)
    screen.blit(uni_val_surf, uni_val_rect)

    tears_val_surf = value_font.render(str(int(tears_cried)), True, (163, 126, 44))
    tears_val_rect = tears_val_surf.get_rect(center=tears_pos)
    screen.blit(tears_val_surf, tears_val_rect)

    # date shows
    date_text = now.strftime("%d-%m-%Y")
    date_val_surf = value_font.render(date_text, True, (163, 126, 44))
    date_val_rect = date_val_surf.get_rect(center=date_pos)
    screen.blit(date_val_surf, date_val_rect)

    # show everything
    pygame.display.flip()
    clock.tick(60)

    # basic event handling 
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run_flag = False    