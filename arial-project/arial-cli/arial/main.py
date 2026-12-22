import soundcard as sc
import numpy as np
import time
import threading
import sys
import shutil, subprocess
import platform

SR = 48000
CHUNK = 512
FFT_SIZE = 4096
FMIN = 40
FMAX = 16000
ATTACK = 0.1
GRAVITY = 0.003
SPATIAL = 0.65
BLOCKS = " ▁▂▃▄▅▆▇█"


def make_bands(n):
    edges = np.geomspace(FMIN, FMAX, n + 1)
    centers = np.sqrt(edges[:-1] * edges[1:])
    bin_w = SR / FFT_SIZE
    lo = np.floor(edges[:-1] / bin_w).astype(int)
    hi = np.maximum(lo + 1, np.floor(edges[1:] / bin_w).astype(int))
    eq = (centers / centers[0]) ** 0.2
    return centers, lo, hi, eq

def get_input():
    if platform.system() == "Darwin":
        def find():
            for m in sc.all_microphones():
                if any(k in m.name.lower() for k in ("blackhole", "loopback", "soundflower")):
                    return m
        m = find()
        if m:
            return m
        if shutil.which("brew"):
            ans = input("BlackHole not found. Install it now with Homebrew? (y/n): ")
            if ans.strip().lower() == "y":
                subprocess.run(["brew", "install", "blackhole-2ch"])
                print("Installed. Restart your Mac if arial still can't see it, " "then set up the Multi-Output Device (see README).")
        raise SystemExit("arial needs BlackHole on macOS: brew install blackhole-2ch")
    speaker = sc.default_speaker()
    return sc.get_microphone(id=str(speaker.name), include_loopback=True)
            

def main():
    loopback = get_input()
    
    # Terminal setup
    sys.stdout.write("\033[2J")
    sys.stdout.write("\033[?25l")
    sys.stdout.flush()


    ring = np.zeros(FFT_SIZE)
    lock = threading.Lock()
    running = True

    def capture():
        with loopback.recorder(samplerate = SR, channels = 2) as rec:
            while running:
                data = rec.record(numframes=CHUNK)
                mono = data.mean(axis=1)
                with lock:
                    ring[:-CHUNK] = ring[CHUNK:]
                    ring[-CHUNK:] = mono

    threading.Thread(target=capture, daemon=True).start()


    window = np.hanning(FFT_SIZE)
    freqs = np.fft.rfftfreq(FFT_SIZE, 1 / SR)
    size = None
    sens = 1.0


    try:
        while True:
            cols, lines = shutil.get_terminal_size()
            rows = max(lines - 1, 4)
            n = max(cols // 2, 8)          # each bar is 2 characters wide
            if (n, rows) != size:
                size = (n, rows)
                centers, lo, hi, eq = make_bands(n)
                bars = np.zeros(n)
                fall = np.zeros(n)
                sys.stdout.write("\033[2J")

            with lock:
                x = ring.copy()
            spec = np.abs(np.fft.rfft(x * window)) * 2 / window.sum()

            new = np.empty(n)
            for i in range(n):
                if hi[i] - lo[i] <= 1:  # narrow low bands: interpolate
                    new[i] = np.interp(centers[i], freqs, spec)
                else:
                    new[i] = spec[lo[i]:hi[i]].max()

            new = np.sqrt(new) * eq * sens

            # auto sensitivity (cava autosens)
            peak = new.max()
            if peak > 1.0:
                sens *= 0.97
            elif peak < 0.6:
                sens = min(sens * 1.003, 200)
            new = np.clip(new, 0, 1)

            # spatial smoothing: each bar lifts its neighbours a bit
            for i in range(1, n):
                new[i] = max(new[i], new[i - 1] * SPATIAL)
            for i in range(n - 2, -1, -1):
                new[i] = max(new[i], new[i + 1] * SPATIAL)

            # fast attack + gravity fall
            rising = new > bars
            fall = np.where(rising, 0.0, fall + GRAVITY)
            bars = np.where(rising, bars + (new - bars) * ATTACK, bars - fall)
            bars = np.clip(bars, 0, 1)

            eighths = (bars * rows * 8).astype(int)
            sys.stdout.write("\033[H")            # cursor to top-left
            for r in range(rows):
                level = (rows - 1 - r) * 8
                line = ""
                for e in eighths:
                    k = min(max(e - level, 0), 8)
                    line += BLOCKS[k] + " "
                sys.stdout.write(line + "\n")
            sys.stdout.flush()
            time.sleep(1 / 60)
    except KeyboardInterrupt:
        pass
    finally:
        running = False
        sys.stdout.write("\033[?25h\033[0m\033[2J\033[H")

if __name__ == "__main__":
    main()
