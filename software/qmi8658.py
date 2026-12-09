"""Minimal QMI8658 IMU driver for Waveshare RP2350-Touch-LCD-2.
I2C0 GPIO12 SDA, GPIO13 SCL; acceleration in g, gyro in deg/s.
"""
from machine import I2C, Pin
import time

class QMI8658:
    def __init__(self):
        self.i2c = I2C(0, sda=Pin(12), scl=Pin(13), freq=400000)
        found = self.i2c.scan()
        self.addr = None
        for addr in (0x6B, 0x6A):
            if addr in found and self.i2c.readfrom_mem(addr, 0x00, 1)[0] == 0x05:
                self.addr = addr
                break
        if self.addr is None:
            raise OSError('QMI8658 not found; I2C scan: %s' % str(found))
        self._write(0x08, 0x00)  # disable during configuration
        self._write(0x02, 0x40)  # auto-increment, little-endian
        self._write(0x03, 0x25)  # accel +/-8g, 250Hz
        self._write(0x04, 0x55)  # gyro +/-512dps, ~224Hz
        self._write(0x06, 0x11)  # LPF enabled
        self._write(0x08, 0x03)  # enable accel + gyro
        time.sleep_ms(30)

    def _write(self, reg, value):
        self.i2c.writeto_mem(self.addr, reg, bytes((value,)))

    @staticmethod
    def _s16(lo, hi):
        value = lo | (hi << 8)
        return value - 65536 if value >= 32768 else value

    def read(self):
        data = self.i2c.readfrom_mem(self.addr, 0x35, 12)
        values = [self._s16(data[i], data[i + 1]) for i in range(0, 12, 2)]
        return (values[0] / 4096.0, values[1] / 4096.0,
                values[2] / 4096.0, values[3] / 64.0,
                values[4] / 64.0, values[5] / 64.0)
