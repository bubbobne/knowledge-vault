"""One i3 warning per threshold during a discharge, independent of D-Bus."""
import fcntl
import os
from pathlib import Path
import subprocess
import time

def transition(previous, status, percent):
    if status != "Discharging":
        return (0 if status in ("Full", "Charging") else previous), False
    level = 2 if percent <= 10 else 1 if percent <= 20 else 0
    return max(level, previous), level > previous

def main():
    lock = (Path(os.environ["XDG_RUNTIME_DIR"]) / "i3-battery-alert.lock").open("a")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        return
    battery = Path("/sys/class/power_supply/BAT0")
    previous, bar = 0, None
    while True:
        try:
            status = (battery / "status").read_text().strip()
            percent = int((battery / "capacity").read_text())
        except (OSError, ValueError):
            time.sleep(30)
            continue
        level, warn = transition(previous, status, percent)
        if bar and bar.poll() is None and (warn or status != "Discharging"):
            bar.terminate()
            bar.wait()
        if warn:
            message = "Salva il lavoro e collega subito il caricatore." if level == 2 else "Collega il caricatore."
            bar = subprocess.Popen(["i3-nagbar", "-t", "error" if level == 2 else "warning",
                                    "-m", f"Batteria al {percent}% — {message}"])
        previous = level
        time.sleep(20)

if __name__ == "__main__":
    main()
