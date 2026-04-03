from datetime import datetime

import pygame

MAX_GEARS = 8
GEAR_SPEED_CAP = {0: 0, 1: 40, 2: 80, 3: 120, 4: 160, 5: 200, 6: 240, 7: 280, 8: 320}

ACCEL_RATE = 60
BRAKE_RATE = 80
COAST_RATE = 10

WHITE = (255, 255, 255)
GREY = (140, 140, 140)
GREEN = (80, 220, 80)
RED = (220, 80, 80)
YELLOW = (240, 200, 50)
BG = (20, 20, 20)


def shift_up(current_gear, speed):
    status_msg = ""
    if current_gear < MAX_GEARS:
        next_gear_min = GEAR_SPEED_CAP[current_gear]
        if speed >= next_gear_min - 10:
            current_gear += 1
            status_msg = f"Shifted UP to gear {current_gear}"
        else:
            status_msg = f"Too slow! Need {next_gear_min - 10:.0f} km/h"
    return current_gear, status_msg


def shift_down(current_gear, speed):
    status_msg = ""
    if current_gear > 0:
        prev_gear_cap = GEAR_SPEED_CAP[current_gear - 1]
        if speed <= prev_gear_cap + 10:
            current_gear -= 1
            status_msg = f"Shifted DOWN to gear {current_gear}"
        else:
            status_msg = f"Too fast! Need under {prev_gear_cap + 10:.0f} km/h"
    return current_gear, status_msg


def draw_bar(surface, x, y, w, h, fill_ratio, color, bg=(40, 40, 40)):
    pygame.draw.rect(surface, bg, (x, y, w, h), border_radius=6)
    pygame.draw.rect(surface, color, (x, y, int(w * fill_ratio), h), border_radius=6)


def draw_dots(surface, x, y, value, max_val, dot_r=6, spacing=18, color=(80, 220, 80)):
    for i in range(max_val):
        cx = x + i * spacing
        filled = i < round(value)
        pygame.draw.circle(surface, color if filled else (50, 50, 50), (cx, y), dot_r)


def handle_input(running, current_gear, speed, status_msg):
    keys = pygame.key.get_pressed()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                current_gear, new_msg = shift_up(current_gear, speed)
                if new_msg:
                    status_msg = new_msg
            elif event.key == pygame.K_DOWN:
                current_gear, new_msg = shift_down(current_gear, speed)
                if new_msg:
                    status_msg = new_msg
            elif event.key == pygame.K_ESCAPE:
                running = False
    return running, current_gear, status_msg, keys


def update_physics(dt, keys, speed, current_gear, status_msg):
    cap = GEAR_SPEED_CAP[current_gear]

    if keys[pygame.K_w]:
        if speed < cap:
            speed = min(speed + ACCEL_RATE * dt, cap)
            status_msg = "Accelerating"
        else:
            status_msg = "At gear cap"
    elif keys[pygame.K_s]:
        speed = max(speed - BRAKE_RATE * dt, 0)
        status_msg = "Braking"
    else:
        speed = max(speed - COAST_RATE * dt, 0)

    return speed, status_msg, cap


def render_screen(screen, current_gear, speed, cap, status_msg, keys):
    screen.fill(BG)

    seg_w = 440 // MAX_GEARS
    for g in range(1, MAX_GEARS + 1):
        color = GREEN if g == current_gear else (55, 55, 55)
        pygame.draw.rect(
            screen,
            color,
            (30 + (g - 1) * seg_w + 2, 30, seg_w - 4, 50),
            border_radius=5,
        )
        dot_x = 30 + (g - 1) * seg_w + seg_w // 2
        pygame.draw.circle(screen, WHITE if g == current_gear else GREY, (dot_x, 55), 4)

    speed_ratio = speed / 320
    bar_color = GREEN if speed < cap * 0.75 else YELLOW if speed < cap else RED
    draw_bar(screen, 30, 120, 440, 28, speed_ratio, bar_color)

    if cap > 0:
        cap_x = 30 + int((cap / 320) * 440)
        pygame.draw.line(screen, WHITE, (cap_x, 115), (cap_x, 153), 2)

    pygame.draw.rect(screen, (40, 40, 40), (30, 175, 80, 80), border_radius=8)
    for i in range(current_gear):
        bar_h = 8
        bar_y = 245 - i * (bar_h + 3)
        pygame.draw.rect(screen, GREEN, (38, bar_y, 64, bar_h), border_radius=3)

    speed_dots = int((speed / 320) * 20)
    draw_dots(screen, 130, 215, speed_dots, 20, dot_r=5, spacing=17, color=bar_color)

    accel_on = keys[pygame.K_w]
    brake_on = keys[pygame.K_s]
    pygame.draw.rect(
        screen, GREEN if accel_on else (40, 40, 40), (30, 280, 120, 20), border_radius=4
    )
    pygame.draw.rect(
        screen, RED if brake_on else (40, 40, 40), (160, 280, 120, 20), border_radius=4
    )
    pygame.draw.rect(screen, (40, 40, 40), (290, 280, 180, 20), border_radius=4)

    if "Too" in status_msg:
        pygame.draw.rect(screen, RED, (290, 280, 180, 20), border_radius=4)

    pygame.display.flip()


def main():
    pygame.init()
    screen = pygame.display.set_mode((500, 350))
    pygame.display.set_caption("Speed Test")

    current_gear = 0
    speed = 0.0
    clock = pygame.time.Clock()
    status_msg = ""
    running = True

    while running:
        dt = clock.tick(60) / 1000.0

        running, current_gear, status_msg, keys = handle_input(
            running, current_gear, speed, status_msg
        )

        speed, status_msg, cap = update_physics(
            dt, keys, speed, current_gear, status_msg
        )

        render_screen(screen, current_gear, speed, cap, status_msg, keys)

    pygame.quit()


if __name__ == "__main__":
    main()
