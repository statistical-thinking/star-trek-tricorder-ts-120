# ST7789 landscape adapter for the working Waveshare LCD.py
import framebuf
from LCD import lcd_st7789

WIDTH = 320
HEIGHT = 240

class Display:
    def __init__(self):
        self.lcd = lcd_st7789()  # unchanged, proven Waveshare init
        # MADCTL: MV + MX + BGR (landscape); if mirrored try 0xA8
        self.lcd.write_cmd(0x36)
        self.lcd.write_data(0x28)
        self.lcd.width = WIDTH
        self.lcd.height = HEIGHT
        self.buffer = bytearray(WIDTH * HEIGHT * 2)
        self.fb = framebuf.FrameBuffer(self.buffer, WIDTH, HEIGHT, framebuf.RGB565)
        self.black = self.color(0, 0, 0)

    @staticmethod
    def color(r, g, b):
        # framebuf RGB565 is little-endian in memory on RP2350.
        # Swap bytes so SPI sends high byte first as required by ST7789.
        v = ((r & 248) << 8) | ((g & 252) << 3) | (b >> 3)
        return (v >> 8) | ((v & 255) << 8)

    def show(self):
        lcd = self.lcd
        # Inclusive address endpoints, in landscape orientation.
        lcd.set_windows(0, 0, WIDTH - 1, HEIGHT - 1)
        lcd.dc(1)
        lcd.cs(0)
        lcd.bus.write(self.buffer)
        lcd.cs(1)
