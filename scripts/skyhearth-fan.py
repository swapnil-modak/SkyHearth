#!/usr/bin/env python3
"""
SkyHearth Smart Noctua Fan Controller (Orange Pi Zero 3W + libgpiod v2)
- Turns fan ON when max SoC thermal zone >= TEMP_ON (default 62.0 C)
- Turns fan OFF when max SoC thermal zone <= TEMP_OFF (default 53.0 C)
- Runs a gentle 90-second air flush once per hour to keep the hidden wall outlet adapter cool
"""
import glob
import signal
import subprocess
import sys
import time

CHIP = "gpiochip0"
LINE = "39"          # Orange Pi Zero 3W Physical Pin 40 (PB7)
TEMP_ON = 62.0       # °C to turn fan ON
TEMP_OFF = 53.0      # °C to turn fan OFF
FLUSH_EVERY = 3600   # Gentle hourly flush interval in seconds (0 to disable)
FLUSH_SECS = 90      # Duration of hourly flush in seconds
POLL_SECS = 5

proc = None
state = None


def read_max_temp():
    temps = []
    for p in glob.glob("/sys/class/thermal/thermal_zone*/temp"):
        try:
            temps.append(int(open(p).read().strip()) / 1000.0)
        except Exception:
            pass
    return max(temps) if temps else 65.0


def set_fan(on, reason=""):
    global proc, state
    if state is on and proc and proc.poll() is None:
        return
    if proc:
        proc.terminate()
        try:
            proc.wait(timeout=2)
        except Exception:
            proc.kill()
    val = "1" if on else "0"
    proc = subprocess.Popen(["gpioset", "-c", CHIP, f"{LINE}={val}"])
    state = on
    print(f"Fan {'ON' if on else 'OFF'} ({reason})", flush=True)


def cleanup(_sig, _frame):
    set_fan(False, "shutdown")
    if proc:
        proc.terminate()
    sys.exit(0)


if __name__ == "__main__":
    signal.signal(signal.SIGTERM, cleanup)
    signal.signal(signal.SIGINT, cleanup)

    last_flush = time.monotonic()
    flush_until = 0.0
    set_fan(False, f"startup, temp={read_max_temp():.1f}C")

    while True:
        now = time.monotonic()
        t = read_max_temp()
        if FLUSH_EVERY > 0 and not state and (now - last_flush) >= FLUSH_EVERY:
            flush_until = now + FLUSH_SECS
            last_flush = now
            set_fan(True, f"hourly flush {FLUSH_SECS}s, temp={t:.1f}C")
        elif t >= TEMP_ON:
            flush_until = 0.0
            set_fan(True, f"temp={t:.1f}C >= {TEMP_ON}C")
        elif state and t <= TEMP_OFF and now >= flush_until:
            last_flush = now
            set_fan(False, f"temp={t:.1f}C <= {TEMP_OFF}C")
        time.sleep(POLL_SECS)
