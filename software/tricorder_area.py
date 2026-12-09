import time, math, gc, framebuf
from machine import ADC

# Empirical ambient-temperature offset; adjust after warm-up if needed.
TEMP_OFFSET_C = -15.0

def activate(display, sensor=None):
    global d, f, C, imu, temp_adc, temp_value, temp_last
    d = display
    f = d.fb
    C = d.color
    imu = sensor
    _colors()
    temp_value = None
    temp_last = None
    try:
        temp_adc = ADC(4)  # RP2350 internal temperature sensor
    except Exception:
        temp_adc = None

def _colors():
    global BLACK, ORANGE, AMBER, GRID, DARK, FRAME, YELLOW, RED, GREEN, WHITE, LABEL_EDGE
    BLACK = C(0, 0, 0)
    ORANGE = C(255, 154, 27)
    AMBER = C(255, 204, 62)
    GRID = C(99, 46, 12)
    DARK = C(36, 20, 11)
    FRAME = C(73, 61, 31)  # Same subtle border tone as SIGNAL; radar DARK stays unchanged.
    YELLOW = C(255, 224, 47)
    RED = C(227, 63, 54)
    GREEN = C(123, 207, 84)
    WHITE = C(250, 245, 212)
    LABEL_EDGE = C(85, 24, 15)


# Main radar region: x=8..231, y=34..231; right-side instrument stack.
RX, RY, RW, RH = 8, 34, 224, 198
CX, CY = 100, 139


def text(s, x, y, color):
    f.text(s, x, y, color)


def centered(s, x, y, color):
    text(s, x - 4 * len(s), y, color)


# A tiny 8x8 monochrome glyph buffer, allocated only once.
# Scale each pixel to 2x2 for readable, bold radar labels.
import framebuf
_glyph_data = bytearray(8)
_glyph = framebuf.FrameBuffer(_glyph_data, 8, 8, framebuf.MONO_HLSB)


def radar_label(s, x, y, color):
    # Dark offset acts as a simple outline/shadow against amber radar.
    for dy, dx, ink in ((1, 1, LABEL_EDGE), (0, 0, color)):
        for i, ch in enumerate(s):
            _glyph.fill(0)
            _glyph.text(ch, 0, 0, 1)
            for gy in range(8):
                for gx in range(8):
                    if _glyph.pixel(gx, gy):
                        f.fill_rect(x + i * 16 + gx * 2 + dx,
                                    y + gy * 2 + dy, 2, 2, ink)


def thick_sweep(angle):
    # Draw ONE opaque, contiguous 5-pixel-wide radar hand.
    # Bresenham walks every centerline pixel; a solid 5x5 stamp
    # prevents rounding gaps between offset parallel lines.
    x0, y0 = CX, CY
    x1 = CX + int(185 * math.cos(angle))
    y1 = CY - int(185 * math.sin(angle))
    dx = abs(x1 - x0)
    dy = abs(y1 - y0)
    sx = 1 if x0 < x1 else -1
    sy = 1 if y0 < y1 else -1
    err = dx - dy
    left, top = RX + 1, RY + 1
    right, bottom = RX + RW - 2, RY + RH - 2
    while True:
        # Clip each solid stamp to the radar viewport, not the sidebar.
        xa = max(left, x0 - 2)
        xb = min(right, x0 + 2)
        ya = max(top, y0 - 2)
        yb = min(bottom, y0 + 2)
        if xa <= xb and ya <= yb:
            f.fill_rect(xa, ya, xb - xa + 1, yb - ya + 1, AMBER)
        if x0 == x1 and y0 == y1:
            break
        e2 = 2 * err
        if e2 > -dy:
            err -= dy
            x0 += sx
        if e2 < dx:
            err += dx
            y0 += sy


def ring(radius, color):
    # Circular rings cropped to the orange scanner viewport.
    last_x = CX + radius
    last_y = CY
    for i in range(1, 49):
        a = (i * 2 * math.pi) / 48
        x = CX + int(radius * math.cos(a))
        y = CY + int(radius * math.sin(a))
        # Draw individual pixels only inside viewport; avoid spilling into sidebar.
        # Segment clipping is not required for circles wholly inside the viewport.
        if (RX + 1 <= x < RX + RW - 1 and RY + 1 <= y < RY + RH - 1 and
            RX + 1 <= last_x < RX + RW - 1 and RY + 1 <= last_y < RY + RH - 1):
            f.line(last_x, last_y, x, y, color)
        last_x, last_y = x, y


def filled_triangle(x, y, color):
    # 13 pixels high, 15 wide: approximately 25% larger than v0.4.
    for dy in range(13):
        half = (dy * 7) // 12
        f.hline(x - half, y - 6 + dy, 2 * half + 1, color)


def round_rect(x, y, w, h, radius, color):
    # Filled rounded rectangle using integer spans; no extra framebuffer.
    # Corners are symmetric and stay entirely within the requested bounds.
    for yy in range(h):
        inset = 0
        if yy < radius:
            d = radius - yy - 1
            inset = radius - int(math.sqrt(radius * radius - d * d))
        elif yy >= h - radius:
            d = yy - (h - radius)
            inset = radius - int(math.sqrt(radius * radius - d * d))
        f.hline(x + inset, y + yy, w - 2 * inset, color)


def sensor_value(y, value):
    round_rect(246, y, 56, 19, 6, YELLOW)
    centered(value, 274, y + 6, BLACK)


def temperature_value(y):
    global temp_last, temp_value
    now = time.ticks_ms()
    if temp_last is None or time.ticks_diff(now, temp_last) >= 1000:
        temp_last = now
        try:
            voltage = sum(temp_adc.read_u16() for _ in range(8)) / 8 * 3.3 / 65535
            measured = 27 - (voltage - 0.706) / 0.001721
            temp_value = measured if temp_value is None else 0.75 * temp_value + 0.25 * measured
        except Exception:
            temp_value = None
    if temp_value is None:
        sensor_value(y, 'N/A')
    else:
        label = '%d C' % round(temp_value + TEMP_OFFSET_C)
        sensor_value(y, label)
        # Draw a degree symbol in the blank glyph cell.
        x = 274 - 4 * len(label) + 8 * (len(label) - 2) + 2
        f.rect(x, y + 6, 3, 3, BLACK)


def lifeform_positions(t):
    # Three simulated people: gently wandering, sometimes approaching or
    # separating. Smooth, bounded paths keep them in the upper-right radar.
    # Independent slow frequencies avoid rigid synchronized motion.
    paths = (
        (163, 79, 5.0, 3.0, 0.39, 0.27, 0.3, 1.1),
        (192, 91, 6.0, 4.0, 0.31, 0.43, 2.2, 0.6),
        (177, 114, 5.0, 5.0, 0.47, 0.34, 4.0, 2.7),
    )
    for x, y, ax, ay, fx, fy, px, py in paths:
        yield (int(x + ax * math.sin(fx * t + px)),
               int(y + ay * math.sin(fy * t + py)))


def draw(t, pitch, roll, turn, live):
    f.fill(BLACK)
    # Title bar, without an outer frame.
    f.fill_rect(8, 8, 304, 21, YELLOW)
    centered('AREA SCANNER', 160, 15, BLACK)
    f.fill_rect(RX, RY, RW, RH, ORANGE)
    # Coordinate grid, crosshair and ranging circles.
    for x in range(RX + 24, RX + RW, 30):
        f.vline(x, RY, RH, GRID)
    for y in range(RY + 19, RY + RH, 29):
        f.hline(RX, y, RW, GRID)
    for radius in (16, 38, 62, 87):
        ring(radius, DARK)
    # Both crosshair axes are exactly one pixel wide.
    f.hline(RX + 1, CY, RW - 2, RED)
    f.vline(CX, RY + 1, RH - 2, RED)
    # Sweep: visual effect, not an environmental measurement.
    a = t * 0.75
    thick_sweep(a)
    f.fill_rect(CX - 3, CY - 3, 7, 7, YELLOW)
    # Three fictional lifeform markers (not actual sensor detections).
    for x, y in lifeform_positions(t):
        filled_triangle(x, y, RED)
    # UNKNOWN: only the white point, no triangle.
    # UNKNOWN pulses gently in size (4..6 px radius), not by blinking off.
    dot_radius = 5 + int(round(math.sin(t * 2.5)))
    f.ellipse(48, 96, dot_radius, dot_radius, WHITE, True)
    radar_label('UNKNOWN', 17, 61, RED)
    radar_label('LIFEFORMS', 82, 158, RED)
    f.rect(RX, RY, RW, RH, YELLOW)
    # The right-hand side uses REAL IMU readings when available.
    f.fill_rect(242, 41, 64, 21, YELLOW)
    centered('MODE', 274, 48, BLACK)
    # 2 seconds ON, 2 seconds OFF (full four-second cycle).
    status_on = (int(t // 2) % 2 == 0)
    if status_on:
        f.fill_rect(242, 70, 64, 21, RED)
        centered('LIVE' if live else 'DEMO', 274, 77, BLACK)
    else:
        f.fill_rect(242, 70, 64, 21, BLACK)
    f.fill_rect(242, 121, 64, 21, GREEN)
    centered('TEMP', 274, 128, BLACK)
    temperature_value(150)
    f.fill_rect(242, 177, 64, 21, GREEN)
    centered('MOVE', 274, 184, BLACK)
    sensor_value(206, '%+d' % int(turn))
