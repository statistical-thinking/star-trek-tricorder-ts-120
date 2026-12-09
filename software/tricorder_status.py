# TS-120 SYSTEM STATUS - standalone animation module for shared launcher.
import math
from machine import ADC, Pin

# Waveshare RP2350-Touch-LCD-2: GPIO28, 200k/100k divider.
BAT_ADC_PIN = 28
ADC_REF = 3.3
DIVIDER = 3.0
# Approximate single-cell LiPo discharge curve under light load.
CURVE = ((3.3,0),(3.5,5),(3.6,10),(3.7,25),(3.75,40),(3.8,55),(3.9,75),(4.0,85),(4.1,95),(4.2,100))

def estimate(v):
    for (lo,a),(hi,b) in zip(CURVE,CURVE[1:]):
        if v <= hi:
            return max(0, min(100, round(a+(b-a)*(v-lo)/(hi-lo))))
    return 100

def sample(t):
    global voltage, last_sample
    if t-last_sample < 1.0:
        return
    last_sample = t
    try:
        v = sum(adc.read_u16() for _ in range(16))/16/65535*ADC_REF*DIVIDER
        voltage = (v if voltage is None else 0.75*voltage+0.25*v) if 2.5 <= v <= 4.35 else None
    except Exception:
        voltage = None


# Optional callback returning an actual battery percentage (0..100), or None.
# Optional override; default uses onboard battery ADC.
battery_reader = None

def activate(display, sensor=None):
    global f, C, BLACK, YELLOW, GREEN, RED, DARK, WHITE, imu, adc, voltage, last_sample
    voltage, last_sample = None, -10.0
    try:
        adc = ADC(Pin(BAT_ADC_PIN))
    except Exception:
        adc = None
    f, C, imu = display.fb, display.color, sensor
    BLACK = C(0,0,0)
    YELLOW = C(255,214,54)
    GREEN = C(82,207,99)
    RED = C(224,65,51)
    DARK = C(85,67,29)
    WHITE = C(242,241,218)

def center(s,x,y,c):
    f.text(s,x-len(s)*4,y,c)

def rounded(x,y,w,h,c):
    r=6
    for dy in range(h):
        edge=min(dy,h-1-dy)
        inset=0 if edge>=r else r-int(math.sqrt(r*r-(r-edge-1)**2))
        f.hline(x+inset,y+dy,w-2*inset,c)

def draw(t):
    f.fill(BLACK)
    f.fill_rect(8,8,304,21,YELLOW)
    center('SYSTEM STATUS',160,15,BLACK)
    # Stylized TOS tricorder schematic, not a measured hardware diagram.
    f.rect(25,45,99,157,YELLOW)
    f.rect(29,49,91,57,YELLOW)
    f.rect(36,55,77,32,GREEN)
    for i in range(5):
        f.fill_rect(42+i*14,92,9,7, GREEN if int(t*3+i)%5 else YELLOW)
    f.rect(29,111,91,36,YELLOW)
    for i in range(4):
        f.hline(36,117+i*7,77,DARK)
    f.rect(29,152,91,46,YELLOW)
    for i in range(5):
        f.hline(36,158+i*7,77,DARK)
    y=50+int((t*42)%147)
    f.hline(30,y,89,GREEN)
    f.text('STARFLEET',145,49,YELLOW)
    f.text('TRICORDER TS-120',145,63,WHITE)
    f.text('POWER CELL',145,94,YELLOW)
    f.rect(145,107,151,23,YELLOW)
    f.fill_rect(296,114,5,9,YELLOW)
    sample(t)
    level=estimate(voltage) if voltage is not None else None
    if battery_reader is not None:
        try:
            value=battery_reader()
            if value is not None:
                level=max(0,min(100,int(value)))
        except Exception:
            pass
    for i in range(10):
        active=level is not None and level >= (i+1)*10
        f.fill_rect(149+i*14,111,11,15,(RED if level is not None and level<=20 else GREEN) if active else DARK)
    f.text('DISPLAY',145,141,YELLOW)
    f.text('ACTIVE',250,141,GREEN)
    f.text('SELF TEST',145,163,YELLOW)
    for i in range(10):
        f.fill_rect(145+i*16,177,12,8,GREEN if i<=int(t*4)%10 else DARK)
    warning = imu is None or (level is not None and level <= 10)
    rounded(13,219,294,18,RED if warning else GREEN)
    center('CHECK SYSTEMS' if warning else 'ALL SYSTEMS NORMAL',160,224,BLACK)
