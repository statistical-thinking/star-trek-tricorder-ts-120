# TS-120 MOTION SCANNER - real QMI8658 measurements
# Full scale for the visualization (not sensor hardware range).
import math

ACC_FULL_SCALE = 2.0  # g
GYRO_FULL_SCALE = 180.0  # degrees/s
SEGMENTS = 12
ACC_THRESHOLD = 0.8  # g
GYRO_THRESHOLD = 180.0  # degrees/s
MOVEMENT_HOLD = 0.6  # seconds


def activate(display, sensor=None):
    global f, imu, BLACK, YELLOW, GREEN, RED, DARK, levels, previous_acc, moving_until
    f = display.fb
    imu = sensor
    c = display.color
    BLACK = c(0, 0, 0)
    YELLOW = c(255, 214, 54)
    GREEN = c(82, 207, 99)
    RED = c(224, 65, 51)
    DARK = c(28, 28, 28)
    levels = [0.0] * 6
    previous_acc = None
    moving_until = -1.0


def center(text, x, y, color):
    f.text(text, x - len(text) * 4, y, color)


def rounded(x,y,w,h,c):
    r=6
    for dy in range(h):
        edge=min(dy,h-1-dy)
        inset=0 if edge>=r else r-int(math.sqrt(r*r-(r-edge-1)**2))
        f.hline(x+inset,y+dy,w-2*inset,c)

def draw(t):
    global previous_acc, moving_until
    valid = False
    if imu is not None:
        try:
            values = imu.read()
            for i in range(6):
                scale = ACC_FULL_SCALE if i < 3 else GYRO_FULL_SCALE
                target = min(SEGMENTS, abs(values[i]) * SEGMENTS / scale)
                levels[i] += (target - levels[i]) * (0.85 if target > levels[i] else 0.22)
            ax, ay, az, gx, gy, gz = values
            acc_delta = 0.0
            if previous_acc is not None:
                acc_delta = sum((values[i] - previous_acc[i]) ** 2 for i in range(3)) ** 0.5
            previous_acc = (ax, ay, az)
            acc_magnitude = (ax*ax + ay*ay + az*az) ** 0.5
            gyro_magnitude = (gx*gx + gy*gy + gz*gz) ** 0.5
            if acc_delta > ACC_THRESHOLD or abs(acc_magnitude - 1.0) > ACC_THRESHOLD or gyro_magnitude > GYRO_THRESHOLD:
                moving_until = t + MOVEMENT_HOLD
            valid = True
        except (OSError, ValueError, TypeError):
            pass
    if not valid:
        previous_acc = None
        moving_until = -1.0
        for i in range(6):
            levels[i] = 0.0
    f.fill(BLACK)
    f.fill_rect(8, 8, 304, 21, YELLOW)
    center('MOTION SCANNER', 160, 15, BLACK)
    f.fill_rect(8, 38, 145, 17, RED)
    f.fill_rect(167, 38, 145, 17, GREEN)
    center('ACCELERATION', 80, 43, BLACK)
    center('GYROSCOPE', 239, 43, BLACK)
    f.vline(160, 69, 135, YELLOW)
    for i, x in enumerate((17, 66, 115, 176, 225, 274)):
        n = int(levels[i] + 0.5)
        for j in range(SEGMENTS):
            color = DARK
            if j < n:
                color = GREEN if j < 5 else YELLOW if j < 9 else RED
            f.fill_rect(x, 181 - j * 10, 29, 7, color)
        center('XYZ'[i % 3], x + 14, 195, YELLOW)
    moving = valid and t <= moving_until
    rounded(13, 219, 294, 18, RED if moving or not valid else GREEN)
    center(('CRITICAL MOVEMENT' if moving else 'NORMAL MOVEMENT') if valid else 'SENSOR UNAVAILABLE', 160, 224, BLACK)
