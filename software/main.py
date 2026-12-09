# TOS Tricorder five-mode launcher v0.8
# Waveshare RP2350 Touch LCD 2 (ST7789, CST816D, QMI8658).
# Start MEDICAL by default; each new touch advances MED -> AREA -> SIG -> MOTION -> STATUS -> MED.
# Uses ONE shared 320x240 framebuffer. Thonny STOP / Ctrl+C supported.
import time
import gc
import math
from machine import I2C, Pin
from lcd_adapter import Display
from qmi8658 import QMI8658
import tricorder_med as med
import tricorder_area as area
import tricorder_sig as sig
import tricorder_status as status
import tricorder_motion as motion

START_DELAY_SECONDS = 5
FPS = 12
# Native CST816D coordinates are typically 240x320 (portrait).
# With ST7789 MADCTL=0x28 (landscape), use orientation 0 initially.
# Touch coordinates are not used for switching; any valid touch works.
TOUCH_ROTATION = 0
TOUCH_DEBUG = False  # True prints native and mapped coordinates on touch-down
TOUCH_POLL_MS = 50
TOUCH_ADDRESS = 0x15

MODE_NAMES = ('MEDICAL', 'AREA', 'SIGNAL', 'MOTION', 'SYSTEM STATUS')


def touch_to_screen(rx, ry):
    # raw touch range x=0..239, y=0..319; screen x=0..319, y=0..239.
    if TOUCH_ROTATION == 0:
        return 319 - ry, rx
    if TOUCH_ROTATION == 1:
        return ry, 239 - rx
    if TOUCH_ROTATION == 2:
        return 319 - ry, 239 - rx
    return ry, rx


class Touch:
    def __init__(self):
        # Touch and QMI8658 share I2C0, pins GP12/GP13.
        # No interrupt handler: I2C transactions only in the main loop.
        self.bus = I2C(0, sda=Pin(12), scl=Pin(13), freq=400000)
        self.pressed = False
        self.enabled = TOUCH_ADDRESS in self.bus.scan()
        if not self.enabled:
            print('WARNING: CST816D touch not found at 0x15.')

    def poll(self):
        # Return coordinates ONLY on a new touch-down, not while held.
        if not self.enabled:
            return None
        try:
            data = self.bus.readfrom_mem(TOUCH_ADDRESS, 0x02, 5)
            count = data[0] & 0x0f
            down = count == 1
            if down:
                rx = ((data[1] & 0x0f) << 8) | data[2]
                ry = ((data[3] & 0x0f) << 8) | data[4]
                if rx >= 240 or ry >= 320:
                    return None
                if not self.pressed:
                    self.pressed = True
                    sx, sy = touch_to_screen(rx, ry)
                    if TOUCH_DEBUG:
                        print('Touch raw:', rx, ry, 'screen:', sx, sy)
                    return sx, sy
            else:
                self.pressed = False
        except OSError as exc:
            # Do not let a momentary touch read error stop the scanners.
            self.pressed = False
            if TOUCH_DEBUG:
                print('Touch read:', exc)
        return None


def main():
    print('TRICORDER v0.8 - starting MEDICAL in %d seconds.' % START_DELAY_SECONDS)
    print('Ctrl+C during countdown cancels automatic start.')
    time.sleep(START_DELAY_SECONDS)
    d = Display()
    try:
        imu = QMI8658()
        print('QMI8658 ready.')
    except Exception as exc:
        imu = None
        print('QMI8658 unavailable:', exc)
    touch = Touch()

    current = 0
    mode_start = time.ticks_ms()
    last_sample = mode_start
    next_frame = mode_start
    next_touch = mode_start
    pitch = roll = turn = 0.0
    live = imu is not None
    med.activate(d, imu)
    print('MEDICAL active. Each tap advances to the next mode.')

    while True:
        now = time.ticks_ms()
        if time.ticks_diff(now, next_touch) >= 0:
            next_touch = time.ticks_add(now, TOUCH_POLL_MS)
            tap = touch.poll()
            if tap is not None:
                current = (current + 1) % len(MODE_NAMES)
                mode_start = now
                last_sample = now
                next_frame = now
                if current == 0:
                    med.activate(d, imu)
                elif current == 1:
                    area.activate(d, imu)
                    pitch = roll = turn = 0.0
                    live = imu is not None
                elif current == 2:
                    sig.activate(d, imu)
                elif current == 3:
                    motion.activate(d, imu)
                elif current == 4:
                    status.activate(d, imu)
                print('Mode:', MODE_NAMES[current])
                gc.collect()

        now = time.ticks_ms()
        wait = time.ticks_diff(next_frame, now)
        if wait > 0:
            time.sleep_ms(min(wait, 10))
            continue
        next_frame = time.ticks_add(now, 1000 // FPS)
        elapsed = time.ticks_diff(now, mode_start) / 1000.0

        if current == 0:
            med.draw(elapsed)
        elif current == 1:
            dt = max(0.0, min(0.25, time.ticks_diff(now, last_sample) / 1000.0))
            last_sample = now
            if live:
                try:
                    ax, ay, az, gx, gy, gz = imu.read()
                    new_pitch = math.atan2(-ax, math.sqrt(ay * ay + az * az)) * 180 / math.pi
                    new_roll = math.atan2(ay, az) * 180 / math.pi
                    pitch += 0.18 * (new_pitch - pitch)
                    roll += 0.18 * (new_roll - roll)
                    turn = (turn + gz * dt) % 360
                except OSError as exc:
                    print('AREA IMU error; DEMO mode:', exc)
                    live = False
            if not live:
                pitch = 12 * math.sin(elapsed * 1000 / 1500)
                roll = 18 * math.sin(elapsed * 1000 / 2100)
                turn = 30 * math.sin(elapsed * 1000 / 3000)
            area.draw(elapsed, pitch, roll, turn, live)
        elif current == 2:
            sig.read_sensor()
            sig.advance_waves()
            sig.draw(elapsed)
        elif current == 3:
            motion.draw(elapsed)
        elif current == 4:
            status.draw(elapsed)
        d.show()
        time.sleep_ms(2)  # Keep Thonny STOP responsive.


try:
    main()
except KeyboardInterrupt:
    print('Tricorder stopped. REPL ready.')
