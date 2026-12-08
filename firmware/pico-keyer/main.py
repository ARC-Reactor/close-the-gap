# Close the Gap - Phase 0C: Raspberry Pi Pico Morse beacon and iambic keyer
# MicroPython. Copy to the Pico as main.py (Thonny: File > Save as > Raspberry Pi Pico).
#
# On boot it sends CALLSIGN once, then works as an iambic keyer from two buttons
# (or a paddle). Output drives an LED, an active buzzer and, optionally, a transistor
# that keys the Phase 0A oscillator.
#
# Starter code: check pin numbers against your wiring before powering up.

from machine import Pin
import time

CALLSIGN = "N0CALL"   # change to your callsign
WPM = 15              # speed for the boot beacon and the keyer

LED_PIN = 15          # LED via 330 ohm to GND
BUZZER_PIN = 14       # active 3.3 V buzzer to GND
KEY_OUT_PIN = 13      # optional: 1 kohm to PN2222A base, keys the 0A oscillator
DIT_PIN = 16          # button/paddle to GND (internal pull-up)
DAH_PIN = 17          # button/paddle to GND (internal pull-up)

MORSE = {
    "A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".", "F": "..-.",
    "G": "--.", "H": "....", "I": "..", "J": ".---", "K": "-.-", "L": ".-..",
    "M": "--", "N": "-.", "O": "---", "P": ".--.", "Q": "--.-", "R": ".-.",
    "S": "...", "T": "-", "U": "..-", "V": "...-", "W": ".--", "X": "-..-",
    "Y": "-.--", "Z": "--..",
    "0": "-----", "1": ".----", "2": "..---", "3": "...--", "4": "....-",
    "5": ".....", "6": "-....", "7": "--...", "8": "---..", "9": "----.",
    "/": "-..-.", "?": "..--..", ".": ".-.-.-", ",": "--..--", "=": "-...-",
}

led = Pin(LED_PIN, Pin.OUT, value=0)
buzzer = Pin(BUZZER_PIN, Pin.OUT, value=0)
key_out = Pin(KEY_OUT_PIN, Pin.OUT, value=0)
dit_in = Pin(DIT_PIN, Pin.IN, Pin.PULL_UP)
dah_in = Pin(DAH_PIN, Pin.IN, Pin.PULL_UP)


def dit_ms(wpm):
    """PARIS standard: one dit lasts 1200 / WPM milliseconds."""
    return 1200 // wpm


def key(on):
    led.value(on)
    buzzer.value(on)
    key_out.value(on)


def element(units, unit_ms):
    """Key down for `units` dits, then one dit of silence (inter-element gap)."""
    key(1)
    time.sleep_ms(units * unit_ms)
    key(0)
    time.sleep_ms(unit_ms)


def send_text(text, wpm=WPM):
    unit = dit_ms(wpm)
    for word in text.upper().split():
        for ch in word:
            code = MORSE.get(ch)
            if code is None:
                continue
            for sym in code:
                element(1 if sym == "." else 3, unit)
            time.sleep_ms(2 * unit)   # letter gap = 3 units (1 already spent)
        time.sleep_ms(4 * unit)       # word gap = 7 units (3 already spent)


def iambic_keyer(wpm=WPM):
    """Squeeze both paddles to alternate dit-dah. Holding one repeats it."""
    unit = dit_ms(wpm)
    last = None
    while True:
        dit = not dit_in.value()   # pressed = pulled to GND = 0
        dah = not dah_in.value()
        if dit and dah:
            nxt = "-" if last == "." else "."
        elif dit:
            nxt = "."
        elif dah:
            nxt = "-"
        else:
            last = None
            time.sleep_ms(2)
            continue
        element(1 if nxt == "." else 3, unit)
        last = nxt


send_text(CALLSIGN)
iambic_keyer()
