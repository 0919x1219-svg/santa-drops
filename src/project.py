import array
import os
import random
import sys
import pygame

WIDTH, HEIGHT = 960, 540
WHITE = (255, 255, 255)
RED = (200, 40, 50)
DARK_RED = (140, 25, 35)
GOLD = (255, 215, 90)
GREEN = (60, 170, 90)
SCROLL_SPEED = 3
SANTA_X = 180
SANTA_SPEED = 5
SANTA_MIN_Y = 40
SANTA_MAX_Y = 360
LIVES_START = 3
INVULN_FRAMES = 90
GRAVITY = 0.4
PRESENT_SIZE = 18
HOUSE_START_X = 65
HOUSE_GAP = 240
HOUSE_W = 110
HOUSE_H = 70
HOUSE_BASE = HEIGHT + 25
SCORE_HOUSE = 1
SCORE_CHIMNEY = 3
MUSIC_VOLUME = 0.03

OBSTACLE_TYPES = {
    "bird": {"size": (44, 28), "bonus": 0},
    "plane": {"size": (96, 30), "bonus": 3},
    "wire": {"size": (240, 8), "bonus": -2},
}

LEVELS = [
    {"presents": 10, "goal": 8, "spawn": 90, "speed": 6, "kinds": ["bird"]},
    {"presents": 8, "goal": 10, "spawn": 70, "speed": 7, "kinds": ["bird", "plane"]},
    {"presents": 6, "goal": 12, "spawn": 55, "speed": 8, "kinds": ["bird", "plane", "wire"]},
]

BASE_DIR = os.path.dirname(__file__)
FONT_PATH = os.path.join(BASE_DIR, "..", "assets", "fonts", "PressStart2P-Regular.ttf")
MUSIC_DIR = os.path.join(BASE_DIR, "..", "assets", "music")
MUSIC_END = pygame.USEREVENT + 1

HEART_PIXELS = [
    "01010",
    "11111",
    "11111",
    "01110",
    "00100",
]


def load_font(size):
    try:
        return pygame.font.Font(FONT_PATH, size)
    except (FileNotFoundError, OSError):
        return pygame.font.Font(None, size + 10)


def load_playlist():
    try:
        files = sorted(
            f for f in os.listdir(MUSIC_DIR) if f.lower().endswith((".ogg", ".mp3", ".wav"))
        )
    except FileNotFoundError:
        return []
    return [os.path.join(MUSIC_DIR, f) for f in files]


def play_track(playlist, index):
    if not playlist:
        return
    try:
        pygame.mixer.music.load(playlist[index])
        pygame.mixer.music.set_volume(MUSIC_VOLUME)
        pygame.mixer.music.play()
    except pygame.error:
        print("Could not play", playlist[index])


def make_sound(notes, volume=0.05):
    init = pygame.mixer.get_init()
    if not init:
        return None
    rate, fmt, channels = init
    if fmt != -16:
        return None
    samples = array.array("h")
    amp = int(32767 * volume)
    for freq, ms in notes:
        count = int(rate * ms / 1000)
        for i in range(count):
            fade = 1 - i / count
            value = amp if (i * freq / rate) % 1 < 0.5 else -amp
            value = int(value * fade)
            for _ in range(channels):
                samples.append(value)
    return pygame.mixer.Sound(buffer=samples.tobytes())


def make_sounds():
    return {
        "drop": make_sound([(700, 60), (450, 60)]),
        "house": make_sound([(260, 90)]),
        "chimney": make_sound([(660, 70), (880, 70), (1320, 120)]),
        "hit": make_sound([(160, 120), (110, 200)]),
        "clear": make_sound([(523, 100), (659, 100), (784, 100), (1047, 250)]),
        "lose": make_sound([(392, 150), (330, 150), (262, 300)]),
    }


def play_sfx(sounds, name):
    sound = sounds.get(name)
    if sound:
        sound.play()


def toggle_fullscreen(fullscreen):
    pygame.display.toggle_fullscreen()
    return not fullscreen


def draw_text(screen, text, font, color, center, shadow=None):
    if shadow:
        shadow_surface = font.render(text, True, shadow)
        screen.blit(shadow_surface, shadow_surface.get_rect(center=(center[0] + 4, center[1] + 4)))
    surface = font.render(text, True, color)
    screen.blit(surface, surface.get_rect(center=center))


def draw_houses(bg):
    w, h = HOUSE_W, HOUSE_H
    base = HOUSE_BASE
    for x in range(HOUSE_START_X, WIDTH, HOUSE_GAP):
        pygame.draw.rect(bg, (70, 40, 45), (x, base - h, w, h))
        pygame.draw.polygon(
            bg, (235, 240, 250),
            [(x - 10, base - h), (x + w + 10, base - h), (x + w // 2, base - h - 50)],
        )
        pygame.draw.rect(bg, (120, 50, 40), (x + w - 35, base - h - 40, 16, 30))
        pygame.draw.rect(bg, (235, 240, 250), (x + w - 38, base - h - 46, 22, 8))
        pygame.draw.rect(bg, GOLD, (x + 18, base - 50, 20, 20))
        pygame.draw.rect(bg, GOLD, (x + 60, base - 50, 20, 20))


def create_background():
    bg = pygame.Surface((WIDTH, HEIGHT))
    top, bottom = (10, 15, 45), (45, 70, 120)
    for y in range(HEIGHT):
        t = y / HEIGHT
        color = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        pygame.draw.line(bg, color, (0, y), (WIDTH, y))
    rng = random.Random(7)
    for _ in range(60):
        pygame.draw.rect(bg, WHITE, (rng.randint(0, WIDTH), rng.randint(0, 300), 2, 2))
    pygame.draw.circle(bg, (245, 240, 200), (830, 90), 36)
    draw_houses(bg)
    return bg


def draw_background(screen, background, scroll_x):
    screen.blit(background, (-scroll_x, 0))
    screen.blit(background, (WIDTH - scroll_x, 0))


def make_snow(count=90):
    return [
        [random.randint(0, WIDTH), random.randint(0, HEIGHT),
         random.uniform(0.5, 2.0), random.choice([2, 3, 4])]
        for _ in range(count)
    ]


def update_snow(snow):
    for flake in snow:
        flake[1] += flake[2]
        flake[0] += 0.3
        if flake[1] > HEIGHT:
            flake[1] = -5
            flake[0] = random.randint(0, WIDTH)
        if flake[0] > WIDTH:
            flake[0] = 0


def draw_snow(screen, snow):
    for x, y, _, size in snow:
        pygame.draw.rect(screen, WHITE, (int(x), int(y), size, size))


def draw_santa(screen, y):
    x = SANTA_X
    pygame.draw.rect(screen, GOLD, (x, y + 44, 90, 6))
    pygame.draw.rect(screen, GOLD, (x - 8, y + 34, 10, 16))
    pygame.draw.rect(screen, RED, (x + 6, y + 22, 78, 22))
    pygame.draw.rect(screen, DARK_RED, (x + 6, y + 36, 78, 8))
    pygame.draw.rect(screen, RED, (x + 30, y + 4, 24, 18))
    pygame.draw.rect(screen, (255, 205, 160), (x + 34, y - 10, 16, 14))
    pygame.draw.rect(screen, WHITE, (x + 34, y - 2, 16, 6))
    pygame.draw.rect(screen, RED, (x + 32, y - 18, 20, 10))
    pygame.draw.rect(screen, WHITE, (x + 50, y - 22, 8, 8))


def move_santa(y, keys):
    if keys[pygame.K_UP]:
        y -= SANTA_SPEED
    if keys[pygame.K_DOWN]:
        y += SANTA_SPEED
    return max(SANTA_MIN_Y, min(SANTA_MAX_Y, y))


def get_santa_rect(y):
    return pygame.Rect(SANTA_X, y - 10, 84, 60)


def spawn_obstacle(obstacles, kinds):
    kind = random.choice(kinds)
    info = OBSTACLE_TYPES[kind]
    w, h = info["size"]
    y = random.randint(SANTA_MIN_Y, SANTA_MAX_Y)
    obstacles.append({
        "kind": kind,
        "rect": pygame.Rect(WIDTH + 20, y, w, h),
        "bonus": info["bonus"],
    })


def update_obstacles(obstacles, speed):
    for obstacle in obstacles:
        obstacle["rect"].x -= speed + obstacle["bonus"]
    obstacles[:] = [o for o in obstacles if o["rect"].right > 0]


def draw_bird(screen, rect):
    pygame.draw.rect(screen, (60, 60, 75), rect)
    pygame.draw.rect(screen, (95, 95, 115), (rect.x + 10, rect.y - 8, 18, 10))
    pygame.draw.rect(screen, GOLD, (rect.x - 8, rect.y + 10, 8, 6))
    pygame.draw.rect(screen, WHITE, (rect.x + 4, rect.y + 6, 5, 5))


def draw_plane(screen, rect):
    body = (205, 210, 225)
    wing = (150, 155, 175)
    pygame.draw.rect(screen, body, rect)
    pygame.draw.rect(screen, body, (rect.x - 8, rect.y + 6, 8, 18))
    pygame.draw.rect(screen, wing, (rect.x + 34, rect.y - 10, 22, 12))
    pygame.draw.rect(screen, wing, (rect.x + 34, rect.bottom - 2, 22, 12))
    pygame.draw.rect(screen, wing, (rect.right - 16, rect.y - 12, 12, 14))
    for i in range(4):
        pygame.draw.rect(screen, (90, 130, 190), (rect.x + 10 + i * 12, rect.y + 8, 6, 6))
    pygame.draw.rect(screen, RED, (rect.right - 6, rect.y + 10, 6, 6))


def draw_wire(screen, rect):
    pole = (110, 110, 125)
    pygame.draw.rect(screen, (175, 175, 190), rect)
    pygame.draw.rect(screen, pole, (rect.x, rect.y - 12, 8, rect.h + 24))
    pygame.draw.rect(screen, pole, (rect.right - 8, rect.y - 12, 8, rect.h + 24))
    for x in range(rect.x + 40, rect.right - 30, 50):
        pygame.draw.rect(screen, RED, (x, rect.y - 4, 6, rect.h + 8))


def draw_obstacles(screen, obstacles):
    for obstacle in obstacles:
        rect = obstacle["rect"]
        if obstacle["kind"] == "bird":
            draw_bird(screen, rect)
        elif obstacle["kind"] == "plane":
            draw_plane(screen, rect)
        elif obstacle["kind"] == "wire":
            draw_wire(screen, rect)


def check_hit(santa_y, obstacles):
    santa_rect = get_santa_rect(santa_y)
    for obstacle in obstacles:
        if santa_rect.colliderect(obstacle["rect"]):
            obstacles.remove(obstacle)
            return True
    return False


def drop_present(presents, santa_y):
    x = SANTA_X + 36
    y = santa_y + 52
    presents.append([x, y, 0.0])


def update_presents(presents):
    for present in presents:
        present[2] += GRAVITY
        present[1] += present[2]
    presents[:] = [p for p in presents if p[1] < HEIGHT]


def draw_presents(screen, presents):
    for x, y, _ in presents:
        x, y = int(x), int(y)
        pygame.draw.rect(screen, GREEN, (x, y, PRESENT_SIZE, PRESENT_SIZE))
        pygame.draw.rect(screen, GOLD, (x + PRESENT_SIZE // 2 - 2, y, 4, PRESENT_SIZE))
        pygame.draw.rect(screen, GOLD, (x, y + PRESENT_SIZE // 2 - 2, PRESENT_SIZE, 4))


def get_targets(scroll_x):
    chimneys = []
    houses = []
    for offset in (-scroll_x, WIDTH - scroll_x):
        for x in range(HOUSE_START_X, WIDTH, HOUSE_GAP):
            sx = x + offset
            chimneys.append(
                pygame.Rect(sx + HOUSE_W - 38, HOUSE_BASE - HOUSE_H - 46, 22, 36)
            )
            houses.append(
                pygame.Rect(sx, HOUSE_BASE - HOUSE_H - 10, HOUSE_W, HOUSE_H + 10)
            )
    return chimneys, houses


def spawn_burst(effects, pos, colors, count):
    for _ in range(count):
        effects.append([
            pos[0],
            pos[1],
            random.uniform(-3, 3) - SCROLL_SPEED,
            random.uniform(-5, -1),
            30,
            random.choice(colors),
        ])


def update_effects(effects):
    for p in effects:
        p[0] += p[2]
        p[1] += p[3]
        p[3] += 0.25
        p[4] -= 1
    effects[:] = [p for p in effects if p[4] > 0]


def draw_effects(screen, effects):
    for x, y, _, _, life, color in effects:
        size = 5 if life > 15 else 3
        pygame.draw.rect(screen, color, (int(x), int(y), size, size))


def check_present_hits(presents, scroll_x, effects, sounds):
    chimneys, houses = get_targets(scroll_x)
    remaining = []
    points = 0
    for present in presents:
        rect = pygame.Rect(int(present[0]), int(present[1]), PRESENT_SIZE, PRESENT_SIZE)
        if any(rect.colliderect(c) for c in chimneys):
            spawn_burst(effects, rect.center, [GOLD, WHITE], 24)
            play_sfx(sounds, "chimney")
            points += SCORE_CHIMNEY
        elif any(rect.colliderect(h) for h in houses):
            spawn_burst(effects, rect.center, [GREEN, WHITE], 10)
            play_sfx(sounds, "house")
            points += SCORE_HOUSE
        else:
            remaining.append(present)
    presents[:] = remaining
    return points


def draw_lives(screen, lives):
    size = 5
    for i in range(lives):
        x0 = 20 + i * 44
        y0 = 20
        for row, line in enumerate(HEART_PIXELS):
            for col, cell in enumerate(line):
                if cell == "1":
                    pygame.draw.rect(
                        screen, RED, (x0 + col * size, y0 + row * size, size, size)
                    )


def draw_presents_left(screen, font, count):
    pygame.draw.rect(screen, GREEN, (20, 62, 16, 16))
    pygame.draw.rect(screen, GOLD, (26, 62, 4, 16))
    pygame.draw.rect(screen, GOLD, (20, 68, 16, 4))
    label = font.render(f"x {count}", True, WHITE)
    screen.blit(label, (46, 63))


def draw_score(screen, font, score, level_score, goal):
    goal_color = GOLD if level_score >= goal else WHITE
    lines = [
        (f"Score: {score}", WHITE),
        (f"Goal: {level_score}/{goal}", goal_color),
    ]
    for i, (text, color) in enumerate(lines):
        shadow = font.render(text, True, (0, 0, 0))
        screen.blit(shadow, shadow.get_rect(topright=(WIDTH - 17, 23 + i * 28)))
        surface = font.render(text, True, color)
        screen.blit(surface, surface.get_rect(topright=(WIDTH - 20, 20 + i * 28)))


def draw_level(screen, font, level):
    draw_text(screen, f"Level {level + 1}", font, WHITE, (WIDTH // 2, 30), shadow=(0, 0, 0))


def make_buttons(labels, top_y):
    buttons = []
    for i, label in enumerate(labels):
        rect = pygame.Rect(0, 0, 360, 56)
        rect.center = (WIDTH // 2, top_y + i * 76)
        buttons.append((label, rect))
    return buttons


def get_clicked_button(buttons, pos):
    for label, rect in buttons:
        if rect.collidepoint(pos):
            return label
    return None


def draw_buttons(screen, button_font, buttons):
    mouse_pos = pygame.mouse.get_pos()
    for label, rect in buttons:
        color = RED if rect.collidepoint(mouse_pos) else DARK_RED
        pygame.draw.rect(screen, color, rect, border_radius=8)
        pygame.draw.rect(screen, WHITE, rect, width=3, border_radius=8)
        draw_text(screen, label, button_font, WHITE, rect.center)


def draw_menu(screen, title_font, button_font, buttons):
    draw_text(screen, "Santa's Drop", title_font, WHITE, (WIDTH // 2, 110), shadow=RED)
    draw_buttons(screen, button_font, buttons)


def draw_panel(screen):
    panel = pygame.Surface((800, 380), pygame.SRCALPHA)
    panel.fill((0, 0, 0, 150))
    screen.blit(panel, panel.get_rect(center=(WIDTH // 2, 270)))


def draw_how_to_play(screen, heading_font, small_font):
    draw_panel(screen)
    draw_text(screen, "How to Play", heading_font, GOLD, (WIDTH // 2, 110))
    lines = [
        "Up / Down arrows: move Santa",
        "Space bar: drop a present",
        "Avoid birds, planes, and wires",
        "Drop presents into chimneys",
        "Presents are limited, use them wisely",
        "Reach the goal score to clear each level",
        "F: fullscreen, ESC: back or windowed",
    ]
    for i, line in enumerate(lines):
        draw_text(screen, line, small_font, WHITE, (WIDTH // 2, 165 + i * 42))


def draw_end_screen(screen, title_font, button_font, buttons, title, color, shadow, score):
    draw_panel(screen)
    draw_text(screen, title, title_font, color, (WIDTH // 2, 170), shadow=shadow)
    draw_text(screen, f"Score: {score}", button_font, GOLD, (WIDTH // 2, 235))
    draw_buttons(screen, button_font, buttons)


def main():
    pygame.init()
    pygame.mixer.music.set_endevent(MUSIC_END)
    playlist = load_playlist()
    track_index = 0
    play_track(playlist, track_index)
    sounds = make_sounds()

    screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.SCALED)
    pygame.display.set_caption("Santa's Drop")
    clock = pygame.time.Clock()
    fullscreen = False

    title_font = load_font(48)
    heading_font = load_font(32)
    button_font = load_font(22)
    small_font = load_font(16)

    background = create_background()
    snow = make_snow()
    menu_buttons = make_buttons(["Play", "How to Play", "Exit"], 255)
    over_buttons = make_buttons(["Play Again", "Main Menu"], 320)
    clear_buttons = make_buttons(["Next Level", "Main Menu"], 320)

    scroll_x = 0
    santa_y = 150
    obstacles = []
    presents = []
    effects = []
    spawn_timer = 0
    lives = LIVES_START
    invuln = 0
    level = 0
    cfg = LEVELS[level]
    presents_left = cfg["presents"]
    level_score = 0
    total_score = 0
    new_level = False
    end_title = "GAME OVER"
    state = "menu"
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == MUSIC_END and playlist:
                track_index = (track_index + 1) % len(playlist)
                play_track(playlist, track_index)
            elif event.type == pygame.KEYDOWN and event.key in (pygame.K_f, pygame.K_F11):
                fullscreen = toggle_fullscreen(fullscreen)
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                if fullscreen:
                    fullscreen = toggle_fullscreen(fullscreen)
                else:
                    state = "menu"
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                if state == "play" and presents_left > 0:
                    drop_present(presents, santa_y)
                    presents_left -= 1
                    play_sfx(sounds, "drop")
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if state == "menu":
                    clicked = get_clicked_button(menu_buttons, event.pos)
                    if clicked == "Play":
                        state = "play"
                        level = 0
                        lives = LIVES_START
                        total_score = 0
                        new_level = True
                    elif clicked == "How to Play":
                        state = "howto"
                    elif clicked == "Exit":
                        running = False
                elif state in ("gameover", "win"):
                    clicked = get_clicked_button(over_buttons, event.pos)
                    if clicked == "Play Again":
                        state = "play"
                        level = 0
                        lives = LIVES_START
                        total_score = 0
                        new_level = True
                    elif clicked == "Main Menu":
                        state = "menu"
                elif state == "levelclear":
                    clicked = get_clicked_button(clear_buttons, event.pos)
                    if clicked == "Next Level":
                        state = "play"
                        level += 1
                        new_level = True
                    elif clicked == "Main Menu":
                        state = "menu"

        if new_level:
            cfg = LEVELS[level]
            obstacles.clear()
            presents.clear()
            effects.clear()
            spawn_timer = 0
            presents_left = cfg["presents"]
            level_score = 0
            invuln = 0
            new_level = False

        if state == "play":
            scroll_x = (scroll_x + SCROLL_SPEED) % WIDTH
            santa_y = move_santa(santa_y, pygame.key.get_pressed())
            spawn_timer += 1
            if spawn_timer >= cfg["spawn"]:
                spawn_obstacle(obstacles, cfg["kinds"])
                spawn_timer = 0
            update_obstacles(obstacles, cfg["speed"])
            update_presents(presents)
            level_score += check_present_hits(presents, scroll_x, effects, sounds)
            update_effects(effects)
            if invuln > 0:
                invuln -= 1
            elif check_hit(santa_y, obstacles):
                lives -= 1
                invuln = INVULN_FRAMES
                play_sfx(sounds, "hit")
                if lives <= 0:
                    total_score += level_score
                    end_title = "GAME OVER"
                    state = "gameover"
                    play_sfx(sounds, "lose")
            if state == "play" and presents_left == 0 and not presents:
                total_score += level_score
                if level_score >= cfg["goal"]:
                    play_sfx(sounds, "clear")
                    if level == len(LEVELS) - 1:
                        state = "win"
                    else:
                        state = "levelclear"
                else:
                    end_title = "NO PRESENTS"
                    state = "gameover"
                    play_sfx(sounds, "lose")

        update_snow(snow)
        draw_background(screen, background, scroll_x)
        draw_snow(screen, snow)
        if state == "play":
            draw_obstacles(screen, obstacles)
            draw_presents(screen, presents)
            draw_effects(screen, effects)
            if invuln == 0 or (invuln // 6) % 2 == 0:
                draw_santa(screen, santa_y)
            draw_lives(screen, lives)
            draw_presents_left(screen, small_font, presents_left)
            draw_score(screen, small_font, total_score + level_score, level_score, cfg["goal"])
            draw_level(screen, small_font, level)

        if state == "menu":
            draw_menu(screen, title_font, button_font, menu_buttons)
        elif state == "howto":
            draw_how_to_play(screen, heading_font, small_font)
        elif state == "gameover":
            draw_end_screen(
                screen, title_font, button_font, over_buttons,
                end_title, RED, WHITE, total_score,
            )
        elif state == "levelclear":
            draw_end_screen(
                screen, title_font, button_font, clear_buttons,
                "LEVEL CLEAR", GOLD, DARK_RED, total_score,
            )
        elif state == "win":
            draw_end_screen(
                screen, title_font, button_font, over_buttons,
                "YOU WIN", GOLD, DARK_RED, total_score,
            )

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()