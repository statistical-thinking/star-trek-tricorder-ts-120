import time, math, gc

def activate(display, sensor=None):
    global d, f, C, last_resp, previous_resp, resp_transition_start
    d = display
    f = d.fb
    C = d.color
    last_resp = None
    previous_resp = None
    resp_transition_start = -10.0
    _colors()

def _colors():
    global BLACK, YELLOW, RED, GREEN, WHITE, DARK
    BLACK = C(0, 0, 0)
    YELLOW = C(255, 214, 54)
    RED = C(224, 65, 51)
    GREEN = C(82, 207, 99)
    WHITE = C(242, 241, 218)
    DARK = C(85, 67, 29)


labels = ('TEMP', 'BRAIN', 'LUNGS', 'CELL', 'BLOOD', 'BLOOD')
sub = ('F', 'K3', 'O2', 'RATE', 'O3', 'T2')
xs = (29, 82, 135, 188, 241, 294)

def center_text(s, cx, y, col):
    f.text(s, cx - len(s) * 4, y, col)

def rounded_box(x, y, w, h, radius, color):
    # Filled rounded rectangle, drawn with horizontal runs.
    # No extra image buffer or optional framebuf primitives required.
    r = min(radius, h // 2, w // 2)
    for dy in range(h):
        edge = min(dy, h - 1 - dy)
        if edge >= r:
            inset = 0
        else:
            # Circle quadrant; integer pixel coordinates.
            yy = r - edge - 1
            inset = r - int(math.sqrt(max(0, r * r - yy * yy)))
        f.hline(x + inset, y + dy, w - 2 * inset, color)


# RESP crossfades through dark green when the integer reading changes.
# RGB565 colors are computed without extra buffers or additional libraries.
last_resp = None
previous_resp = None
resp_transition_start = -10.0
RESP_FADE_SECONDS = 0.65

def dim_green(brightness):
    # Convert brightness [0..1] to the existing RGB565 display format.
    return C(int(82 * brightness), int(207 * brightness),
             int(99 * brightness))

def draw(t):
    f.fill(BLACK)
    f.fill_rect(8, 8, 304, 21, YELLOW)
    center_text('MEDICAL SCANNER', 160, 15, BLACK)
    for i, x in enumerate(xs):
        center_text(labels[i], x, 35, YELLOW)
        if sub[i]:
            center_text(sub[i], x, 46, YELLOW)
        # vertical guide, three distinct color bands
        f.fill_rect(x - 3, 65, 6, 37, RED)
        f.fill_rect(x - 3, 102, 6, 63, YELLOW)
        f.fill_rect(x - 3, 165, 6, 38, GREEN)
        for j in range(12):
            yy = 67 + j * 12
            f.hline(x - 10, yy, 20, WHITE if j % 3 == 0 else DARK)
        # Smooth independent signals, not white noise
        if i == 0:
            # Temperature varies much more slowly than other readings.
            v = 0.50 + 0.25 * math.sin(t * 0.12)
            v += 0.025 * math.sin(t * 0.31)
        else:
            v = 0.50 + 0.25 * math.sin(t * (0.6 + i * 0.13) + i * 1.7)
            v += 0.055 * math.sin(t * (1.7 + i * 0.1) + i)
        v = max(0.05, min(0.95, v))
        y = 198 - int(v * 128)
        f.fill_rect(x - 14, y - 2, 28, 5, WHITE)
        f.fill_rect(x - 2, y - 4, 4, 9, WHITE)
    f.hline(10, 211, 300, DARK)
    # Simulated readings, with a soft fade between RESP values.
    global last_resp, previous_resp, resp_transition_start
    pulse = 72 + int(3 * math.sin(t * 0.7))
    resp = 16 + int(2 * math.sin(t * 0.35))
    if last_resp is None:
        last_resp = resp
    elif resp != last_resp:
        previous_resp = last_resp
        last_resp = resp
        resp_transition_start = t

    # Three compact panels, all centered between divider and bottom frame.
    rounded_box(25, 215, 83, 18, 6, RED)
    center_text('PULSE %02d' % pulse, 66, 220, BLACK)

    fade_age = t - resp_transition_start
    if 0.0 <= fade_age < RESP_FADE_SECONDS:
        phase = fade_age / RESP_FADE_SECONDS
        # Cosine easing: gently fade out, then fade in (no hard switch).
        brightness = 0.5 + 0.5 * math.cos(2.0 * math.pi * phase)
        display_resp = previous_resp if phase < 0.5 else last_resp
        rounded_box(119, 215, 83, 18, 6, dim_green(brightness))
        # Keep lettering legible on the darkened background.
        center_text('RESP %02d' % display_resp, 160, 220,
                    BLACK if brightness > 0.48 else dim_green(0.18))
    else:
        rounded_box(119, 215, 83, 18, 6, GREEN)
        center_text('RESP %02d' % resp, 160, 220, BLACK)

    rounded_box(213, 215, 95, 18, 6, YELLOW)
    center_text('HUMANOID', 260, 220, BLACK)

    # One red blinking marker, aligned vertically with the status panels.
    if int(t * 2) % 2 == 0:
        f.fill_rect(12, 220, 7, 7, RED)
