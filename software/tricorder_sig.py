import time, math, gc

def activate(display, sensor=None):
    global d, f, C, imu, sensor_error, samples, phase, wave_strength, wave_offset, filtered_gravity, latest
    d = display
    f = d.fb
    C = d.color
    imu = sensor
    sensor_error = ''
    samples = [[0.0] * HISTORY for _ in range(3)]
    phase = [0.0, 1.7, 3.1]
    wave_strength = [0.0, 0.0, 0.0]
    wave_offset = [0.0, 0.0, 0.0]
    filtered_gravity = [None, None, None]
    latest = (0.0, 0.0, 0.0)
    _colors()

def _colors():
    global BLACK, YELLOW, RED, GREEN, AMBER, WHITE, GRID, DARK, DIM, COLORS
    BLACK = C(0, 0, 0)
    YELLOW = C(255, 214, 54)
    RED = C(229, 82, 72)
    GREEN = C(87, 222, 119)
    AMBER = C(245, 199, 76)
    WHITE = C(241, 239, 217)
    GRID = C(37, 69, 49)
    DARK = C(73, 61, 31)
    DIM = C(136, 145, 118)
    COLORS = (GREEN, YELLOW, RED)

NAMES = ('X', 'Y', 'Z')

# Three vertically stacked traces. The accelerometer measures acceleration
# including gravity. A slow EMA estimates the gravity/baseline component;
# the plots show the difference (dynamic acceleration, in g).
PX, PW = 44, 263
TOPS = (40, 96, 152)
LANE_H = 47
MID_OFFSET = 23
AMPLITUDE = 32.0  # 1g would be 32 pixels; plot is clipped to lane.
HISTORY = PW
samples = [[0.0] * HISTORY for _ in range(3)]
# Each axis has its own continuously scrolling carrier wave.
# Motion changes the wave amplitude and adds a transient displacement.
PHASE_STEP = (0.105, 0.155, 0.073)
BASE_AMP = (5.0, 7.0, 6.0)  # pixels at rest
phase = [0.0, 1.7, 3.1]
wave_strength = [0.0, 0.0, 0.0]
wave_offset = [0.0, 0.0, 0.0]
filtered_gravity = [None, None, None]
latest = (0.0, 0.0, 0.0)


def center_text(s, cx, y, col):
    f.text(s, cx - len(s) * 4, y, col)


def rounded_rect(x, y, w, h, r, color):
    f.fill_rect(x + r, y, w - 2*r, h, color)
    f.fill_rect(x, y + r, w, h - 2*r, color)
    for k in range(r):
        # Small stepped corners, without allocating a circle buffer.
        inset = r - 1 - k
        f.hline(x + inset, y + k, w - 2*inset, color)
        f.hline(x + inset, y + h - 1 - k, w - 2*inset, color)


def read_sensor():
    global imu, sensor_error, latest
    if imu is None:
        return
    try:
        values = imu.read()
        latest = (values[0], values[1], values[2])
        for axis in range(3):
            v = latest[axis]
            baseline = filtered_gravity[axis]
            if baseline is None:
                baseline = v
            else:
                baseline += 0.035 * (v - baseline)
            filtered_gravity[axis] = baseline
            delta = v - baseline
            # Smooth the sensor response so shaking changes the waveform
            # without causing abrupt amplitude jumps.
            wave_strength[axis] += 0.16 * (min(1.0, abs(delta) * 2.5) - wave_strength[axis])
            wave_offset[axis] += 0.22 * (delta - wave_offset[axis])
    except Exception as exc:
        sensor_error = str(exc)
        print('IMU read failed:', sensor_error)
        imu = None


def advance_waves():
    # The animation also runs when the device is perfectly still.
    # Sample history is shifted once per frame, like a classic scope.
    for axis in range(3):
        phase[axis] += PHASE_STEP[axis]
        amplitude = BASE_AMP[axis] + 11.0 * wave_strength[axis]
        # Carrier is a sine wave; a weak second harmonic adds character.
        carrier = (math.sin(phase[axis]) +
                   0.12 * math.sin(2.0 * phase[axis] + axis))
        y_pixels = amplitude * carrier + 12.0 * wave_offset[axis]
        samples[axis].pop(0)
        samples[axis].append(y_pixels)


def draw(t):
    f.fill(BLACK)
    f.fill_rect(8, 8, 304, 21, YELLOW)
    center_text('SIGNAL SCANNER', 160, 15, BLACK)

    for axis in range(3):
        top = TOPS[axis]
        mid = top + MID_OFFSET
        col = COLORS[axis]
        f.rect(PX - 2, top - 2, PW + 4, LANE_H + 4, DARK)
        # Fine scope graticule, with a brighter zero line.
        for x in range(PX + 22, PX + PW, 22):
            f.vline(x, top, LANE_H, GRID)
        for yy in (top + 11, mid, top + 35):
            f.hline(PX, yy, PW, GRID if yy != mid else DARK)
        f.text(NAMES[axis], 17, mid - 4, col)
        # Polyline is drawn from oldest (left) to newest (right).
        series = samples[axis]
        prev = mid
        for j in range(PW):
            yy = mid - int(series[j])
            if yy < top + 1:
                yy = top + 1
            elif yy > top + LANE_H - 2:
                yy = top + LANE_H - 2
            if j:
                f.line(PX + j - 1, prev, PX + j, yy, col)
            prev = yy
        # Mark current sample at right edge.
        f.fill_rect(PX + PW - 2, prev - 1, 3, 3, WHITE)

    # Lower status strip, styled like the existing Medical/GEO screens.
    f.hline(10, 210, 300, DARK)
    if imu is None:
        rounded_rect(13, 215, 294, 18, 5, RED)
        center_text('SENSOR ERROR - CHECK QMI8658', 160, 220, BLACK)
    else:
        for i, x in enumerate((13, 113, 213)):
            rounded_rect(x, 215, 94, 18, 5, COLORS[i])
            # Values are *dynamic* acceleration, not absolute orientation.
            # Numeric readout remains real measured dynamic acceleration.
            delta = latest[i] - filtered_gravity[i] if filtered_gravity[i] is not None else 0.0
            center_text('%+.2fg' % delta, x + 47, 220, BLACK)

