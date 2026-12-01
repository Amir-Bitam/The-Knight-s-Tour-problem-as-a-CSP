"""Interface Pygame du problème du cavalier comme CSP."""

import os
import threading
import time

import pygame

from config import BOARD_SIZE, START, TIME_LIMIT, VARIANTS
from backtracking import solve


WIDTH = 1300
HEIGHT = 800
ART_DIR = os.path.join(os.path.dirname(__file__), "ART")
BOARD_IMAGE_PATH = os.path.join(ART_DIR, "board.jpg")
BOARD_IMAGE = None
BOARD_IMAGE_SIZE = None
BOARD_RATIO = 0.797
BOARD_OFFSET = 0.102
TEXT = (60, 70, 50)

BACKGROUND = (30, 35, 45)
PANEL = (45, 52, 65)
BUTTON = (70, 85, 105)
SELECTED = (45, 125, 175)
DISABLED = (75, 75, 80)
ACCENT = (100, 190, 220)
GOOD = (75, 170, 105)
UI_TEXT = (235, 240, 245)

TIME_OPTIONS = [5, 20, 60]
DESCRIPTIONS = {
    "Simple": "Plain backtracking, moves tried in the fixed order 1 to 8.",
    "H1 Warnsdorff": (
        "Tries first the move that leaves the fewest onward moves (fail-first)."
    ),
    "H2 LCV": "Tries first the move that leaves the most onward moves.",
    "H3 Forward checking": (
        "Rejects moves that create a dead end among unvisited squares."
    ),
    "H4 Warnsdorff + FC": (
        "Warnsdorff ordering combined with forward checking."
    ),
}


def load_knight_image(tile):
    image_path = os.path.join(ART_DIR, "knight.png")
    if not os.path.exists(image_path):
        return None
    image = pygame.image.load(image_path).convert_alpha()
    return pygame.transform.smoothscale(image, (tile, tile))


def draw_board(screen, path, step, tile, ox, oy, font, knight_img):
    global BOARD_IMAGE, BOARD_IMAGE_SIZE
    board_image_size = int(tile * BOARD_SIZE / BOARD_RATIO)
    if BOARD_IMAGE is None or BOARD_IMAGE_SIZE != board_image_size:
        image = pygame.image.load(BOARD_IMAGE_PATH).convert()
        BOARD_IMAGE = pygame.transform.smoothscale(
            image, (board_image_size, board_image_size)
        )
        BOARD_IMAGE_SIZE = board_image_size
    screen.blit(BOARD_IMAGE, (ox, oy))
    board_left = ox + int(board_image_size * BOARD_OFFSET)
    board_top = oy + int(board_image_size * BOARD_OFFSET)
    current_step = min(step, len(path) - 1)
    visited_overlay = pygame.Surface((tile, tile), pygame.SRCALPHA)
    visited_overlay.fill((80, 190, 80, 110))
    for index in range(current_step + 1):
        x, y = path[index]
        cell = pygame.Rect(board_left + x * tile, board_top + y * tile,
                           tile, tile)
        screen.blit(visited_overlay, cell.topleft)
        number = font.render(str(index + 1), True, TEXT)
        number_rect = number.get_rect(center=cell.center)
        screen.blit(number, number_rect)
    if knight_img is not None:
        x, y = path[current_step]
        cell = pygame.Rect(board_left + x * tile, board_top + y * tile,
                           tile, tile)
        knight_rect = knight_img.get_rect(center=cell.center)
        screen.blit(knight_img, knight_rect)


def draw_text(screen, text, position, font, color=UI_TEXT, center=False):
    image = font.render(str(text), True, color)
    rect = image.get_rect()
    if center:
        rect.center = position
    else:
        rect.topleft = position
    screen.blit(image, rect)
    return rect


def draw_button(screen, rect, text, font, selected=False, disabled=False):
    color = BUTTON
    if disabled:
        color = DISABLED
    elif selected:
        color = SELECTED
    pygame.draw.rect(screen, color, rect, border_radius=6)
    pygame.draw.rect(screen, ACCENT, rect, 2, border_radius=6)
    draw_text(screen, text, rect.center, font, UI_TEXT, True)


def draw_table(screen, history, x, y, row_height=27):
    headers = ["Variant", "Result", "Nodes", "Backtracks", "FC cuts", "Time (s)"]
    widths = [158, 95, 65, 84, 62, 66]
    font = pygame.font.SysFont(None, 18)
    small_font = pygame.font.SysFont(None, 18)
    column_x = x
    for index in range(len(headers)):
        draw_text(screen, headers[index], (column_x, y), font, ACCENT)
        column_x += widths[index]

    start = 0
    if len(history) > 8:
        start = len(history) - 8
    row_y = y + 24
    index = start
    while index < len(history):
        item = history[index]
        row_rect = pygame.Rect(x - 3, row_y - 3, 530, row_height)
        if index == len(history) - 1:
            pygame.draw.rect(screen, SELECTED, row_rect, border_radius=3)
        values = [
            item["name"],
            "solved" if item["solved"] else (
                "limit (" + str(item["limit"]) + " s)"
                if item["aborted"] else "no solution"
            ),
            str(item["nodes"]),
            str(item["backtracks"]),
            str(item["pruned"]),
            "{:.3f}".format(item["time"]),
        ]
        column_x = x
        for value_index in range(len(values)):
            draw_text(screen, values[value_index], (column_x, row_y),
                      small_font, UI_TEXT)
            column_x += widths[value_index]
        row_y += row_height
        index += 1


def draw_menu(screen, fonts, selected, time_limit, history):
    screen.fill(BACKGROUND)
    draw_text(screen, "Knight's Tour as a CSP", (750, 18), fonts["title"], ACCENT)
    draw_text(screen, "Search variant", (750, 56), fonts["section"], ACCENT)
    buttons = {}
    variant_index = 0
    for name in VARIANTS:
        rect = pygame.Rect(750, 78 + variant_index * 33, 530, 29)
        draw_button(screen, rect, name, fonts["button"], name == selected)
        buttons["variant:" + name] = rect
        variant_index += 1

    description = DESCRIPTIONS.get(selected, "")
    draw_text(screen, description, (750, 250), fonts["small"], UI_TEXT)
    draw_text(screen, "Time limit", (750, 286), fonts["section"], ACCENT)
    time_index = 0
    for option in TIME_OPTIONS:
        rect = pygame.Rect(750 + time_index * 108, 310, 96, 38)
        draw_button(screen, rect, str(option) + " s", fonts["button"],
                    option == time_limit)
        buttons["time:" + str(option)] = rect
        time_index += 1

    start_rect = pygame.Rect(750, 366, 160, 46)
    clear_rect = pygame.Rect(925, 366, 160, 46)
    quit_rect = pygame.Rect(1100, 366, 160, 46)
    draw_button(screen, start_rect, "Start", fonts["button"])
    draw_button(screen, clear_rect, "Clear table", fonts["button"])
    draw_button(screen, quit_rect, "Quit", fonts["button"])
    buttons["start"] = start_rect
    buttons["clear"] = clear_rect
    buttons["quit"] = quit_rect

    draw_text(screen, "Session history", (750, 433), fonts["section"], ACCENT)
    if history:
        draw_table(screen, history, 750, 461, 27)
    else:
        draw_text(screen, "No searches yet.", (750, 468), fonts["small"])

    draw_board(screen, [START], 0, 70, 20, 20, fonts["board"], fonts["knight"])
    return buttons


def draw_computing(screen, fonts, name, elapsed, limit):
    screen.fill(BACKGROUND)
    draw_text(screen, "Computing... " + name, (WIDTH // 2, 290),
              fonts["title"], ACCENT, True)
    draw_text(screen, "Elapsed: {:.1f} s / limit {} s".format(elapsed, limit),
              (WIDTH // 2, 350), fonts["normal"], UI_TEXT, True)
    dots = int(pygame.time.get_ticks() / 350) % 4
    draw_text(screen, "." * dots, (WIDTH // 2, 410), fonts["title"],
              ACCENT, True)


def draw_animation(screen, fonts, result, step, knight_img):
    screen.fill(BACKGROUND)
    draw_text(screen, "Solution animation", (750, 35), fonts["title"], ACCENT)
    draw_board(screen, result["path"], step, 70, 20, 20,
               fonts["board"], knight_img)
    draw_text(screen, result["name"], (750, 110), fonts["section"], UI_TEXT)
    draw_text(screen, "Move {} / {}".format(step, len(result["path"]) - 1),
              (750, 160), fonts["normal"], ACCENT)
    draw_text(screen, "Nodes: " + str(result["nodes"]),
              (750, 220), fonts["normal"])
    draw_text(screen, "Backtracks: " + str(result["backtracks"]),
              (750, 260), fonts["normal"])
    draw_text(screen, "FC cuts: " + str(result["pruned"]),
              (750, 300), fonts["normal"])
    draw_text(screen, "Time: {:.3f} s".format(result["time"]),
              (750, 340), fonts["normal"])
    skip_rect = pygame.Rect(750, 410, 160, 48)
    draw_button(screen, skip_rect, "Skip", fonts["button"])
    return {"skip": skip_rect}


def draw_results(screen, fonts, history, result, knight_img):
    screen.fill(BACKGROUND)
    draw_text(screen, "Results", (750, 20), fonts["title"], ACCENT)
    if result["path"] is not None:
        draw_board(screen, result["path"], len(result["path"]) - 1,
                   70, 20, 20, fonts["board"], knight_img)
        outcome = "solved in {:.3f} s".format(result["time"])
    else:
        message = "No solution found"
        if result["aborted"]:
            message += " (limit reached)"
        draw_text(screen, message, (370, 300), fonts["normal"], ACCENT, True)
        draw_text(screen, "Nodes: {}    Time: {:.3f} s".format(
            result["nodes"], result["time"]), (370, 340),
            fonts["small"], UI_TEXT, True)
        if result["aborted"]:
            outcome = "limit reached in {:.3f} s".format(result["time"])
        else:
            outcome = "no solution in {:.3f} s".format(result["time"])

    draw_text(screen, result["name"] + " : " + outcome,
              (750, 68), fonts["normal"], UI_TEXT)
    draw_text(screen, "Session history", (750, 112),
              fonts["section"], ACCENT)
    draw_table(screen, history, 750, 143, 27)

    buttons = {}
    replay_rect = pygame.Rect(750, 690, 120, 48)
    new_rect = pygame.Rect(880, 690, 120, 48)
    clear_rect = pygame.Rect(1010, 690, 120, 48)
    quit_rect = pygame.Rect(1140, 690, 120, 48)
    draw_button(screen, replay_rect, "Replay", fonts["button"],
                disabled=result["path"] is None)
    draw_button(screen, new_rect, "New search", fonts["small"])
    draw_button(screen, clear_rect, "Clear table", fonts["small"])
    draw_button(screen, quit_rect, "Quit", fonts["button"])
    buttons["replay"] = replay_rect
    buttons["new"] = new_rect
    buttons["clear"] = clear_rect
    buttons["quit"] = quit_rect
    return buttons


def draw_error(screen, fonts, message):
    screen.fill(BACKGROUND)
    draw_text(screen, "Solver error:", (WIDTH // 2, 300),
              fonts["title"], ACCENT, True)
    draw_text(screen, message, (WIDTH // 2, 355),
              fonts["normal"], UI_TEXT, True)
    back_rect = pygame.Rect(WIDTH // 2 - 80, 420, 160, 48)
    draw_button(screen, back_rect, "Back", fonts["button"])
    return {"back": back_rect}


def start_search(name, time_limit):
    holder = {"result": None, "error": None}

    def worker():
        try:
            order, use_fc = VARIANTS[name]
            holder["result"] = solve(
                order, use_fc, time_limit=time_limit
            )
        except Exception as exception:
            message = str(exception)
            if not message:
                message = exception.__class__.__name__
            holder["error"] = message

    thread = threading.Thread(target=worker, daemon=True)
    thread.start()
    return thread, holder


def run_app():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Knight's Tour as a CSP")
    tile = 70
    knight_img = load_knight_image(tile)
    fonts = {
        "title": pygame.font.SysFont(None, 40),
        "section": pygame.font.SysFont(None, 25),
        "button": pygame.font.SysFont(None, 22),
        "normal": pygame.font.SysFont(None, 27),
        "small": pygame.font.SysFont(None, 19),
        "board": pygame.font.SysFont(None, 22),
        "knight": knight_img,
    }

    screen_name = "menu"
    selected = "H4 Warnsdorff + FC"
    time_limit = TIME_LIMIT
    history = []
    result = None
    worker_thread = None
    holder = None
    search_started = 0
    animation_step = 0
    next_step_time = 0
    final_step_time = None
    error_message = ""
    button_rects = {}
    running = True
    clock = pygame.time.Clock()

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if screen_name == "menu":
                    for button_name in button_rects:
                        if button_rects[button_name].collidepoint(event.pos):
                            if button_name.startswith("variant:"):
                                selected = button_name[len("variant:"):]
                            elif button_name.startswith("time:"):
                                time_limit = int(button_name[len("time:"):])
                            elif button_name == "start":
                                worker_thread, holder = start_search(
                                    selected, time_limit
                                )
                                search_started = time.time()
                                screen_name = "computing"
                            elif button_name == "clear":
                                history = []
                            elif button_name == "quit":
                                running = False
                            break
                elif screen_name == "animation":
                    if button_rects.get("skip", pygame.Rect(0, 0, 0, 0)).collidepoint(
                            event.pos):
                        screen_name = "results"
                elif screen_name == "results":
                    for button_name in button_rects:
                        if button_rects[button_name].collidepoint(event.pos):
                            if button_name == "replay" and result["path"] is not None:
                                animation_step = 0
                                next_step_time = pygame.time.get_ticks() + 300
                                final_step_time = None
                                screen_name = "animation"
                            elif button_name == "new":
                                screen_name = "menu"
                            elif button_name == "clear":
                                history = []
                            elif button_name == "quit":
                                running = False
                            break
                elif screen_name == "error":
                    if button_rects.get("back", pygame.Rect(
                            0, 0, 0, 0)).collidepoint(event.pos):
                        screen_name = "menu"

        if screen_name == "computing" and not worker_thread.is_alive():
            if holder["error"] is not None:
                error_message = holder["error"]
                screen_name = "error"
            else:
                result = holder["result"]
                result["name"] = selected
                result["limit"] = time_limit
                history.append(result)
                if result["path"] is not None:
                    animation_step = 0
                    next_step_time = pygame.time.get_ticks() + 300
                    final_step_time = None
                    screen_name = "animation"
                else:
                    screen_name = "results"

        if screen_name == "menu":
            button_rects = draw_menu(
                screen, fonts, selected, time_limit, history
            )
        elif screen_name == "computing":
            draw_computing(
                screen, fonts, selected, time.time() - search_started,
                time_limit
            )
        elif screen_name == "animation":
            now = pygame.time.get_ticks()
            if animation_step < len(result["path"]) - 1 and now >= next_step_time:
                animation_step += 1
                next_step_time = now + 300
            elif animation_step == len(result["path"]) - 1:
                if final_step_time is None:
                    final_step_time = now
                elif now - final_step_time >= 1000:
                    screen_name = "results"
            button_rects = draw_animation(
                screen, fonts, result, animation_step, knight_img
            )
        elif screen_name == "results":
            button_rects = draw_results(
                screen, fonts, history, result, knight_img
            )
        elif screen_name == "error":
            button_rects = draw_error(screen, fonts, error_message)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
