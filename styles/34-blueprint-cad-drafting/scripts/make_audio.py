#!/usr/bin/env python3
"""
Style 34 — Precision CAD Blueprint & 3D Exploded Teardown ("CALIBER 01")
5-Act Precision Horology & Aerospace Engineering Score (32.00s · 120.0 BPM · 16 Bars):
  - Starts in taut D Minor (REV A tolerance conflict) with crisp mechanical escapement ticks
  - Modulates triumphantly into luminous D Major at t=17.5s when tolerance locks to ±0.002 mm
  - Layered with frame-accurate laser drafting sweeps, tolerance alert ping, micrometer clicks,
    7 sequential metallic assembly snaps, torque lock, and archival vellum stamp thud.
"""
import os
import wave
import numpy as np

SR = 48000
BPM = 120.0
BEAT = 60.0 / BPM       # 0.500s
BAR = 4.0 * BEAT        # 2.000s
TOTAL_BARS = 16
DUR = TOTAL_BARS * BAR  # 32.000s (1,920 frames @ 60fps)
N = int(round(DUR * SR))

# Bars 0-8: Taut D Minor engineering focus (Dm9 -> Bbmaj7 -> Gm9 -> Asus4)
MINOR_CHORDS = [
    [50, 53, 57, 60, 64],  # Dm9
    [46, 50, 53, 57, 62],  # Bbmaj9
    [43, 46, 50, 53, 57],  # Gm9
    [45, 50, 52, 57, 62],  # A7sus4
]
MINOR_BASS = [38, 34, 31, 33]

# Bars 9-15: Triumphant calibrated D Major clarity (Dmaj9 -> Gmaj9 -> Bm9 -> A13)
MAJOR_CHORDS = [
    [50, 54, 57, 61, 64],  # Dmaj9
    [43, 47, 50, 54, 57],  # Gmaj9
    [47, 50, 54, 57, 61],  # Bm9
    [45, 49, 52, 55, 59],  # A13
]
MAJOR_BASS = [38, 31, 35, 33]


def m2hz(m):
    return 440.0 * (2.0 ** ((m - 69.0) / 12.0))


def add_stereo(buf, t0, sig, gain=1.0, pan=0.0):
    i0 = int(round(t0 * SR))
    if i0 >= len(buf) or len(sig) == 0:
        return
    if i0 < 0:
        sig = sig[-i0:]
        i0 = 0
    k = min(len(sig), len(buf) - i0)
    if k <= 0:
        return
    s = sig[:k] * gain
    p = float(np.clip(pan, -1.0, 1.0))
    buf[i0:i0 + k, 0] += s * np.sqrt(0.5 * (1.0 - p))
    buf[i0:i0 + k, 1] += s * np.sqrt(0.5 * (1.0 + p))


def felt_piano(hz, dur=1.9):
    t = np.arange(int(dur * SR), dtype=np.float64) / SR
    sig = (
        np.sin(2.0 * np.pi * hz * t) * 0.65
        + np.sin(2.0 * np.pi * hz * 2.0 * t) * 0.22 * np.exp(-t * 2.4)
        + np.sin(2.0 * np.pi * hz * 3.0 * t) * 0.09 * np.exp(-t * 5.0)
        + np.sin(2.0 * np.pi * hz * 4.0 * t) * 0.04 * np.exp(-t * 9.0)
    )
    env = np.minimum(1.0, t / 0.010) * np.exp(-t * 1.3)
    fade = np.minimum(1.0, np.maximum(0.0, (dur - t) / 0.08))
    return sig * env * fade


def precision_pluck(hz, dur=0.35):
    t = np.arange(int(dur * SR), dtype=np.float64) / SR
    sig = (
        np.sin(2.0 * np.pi * hz * t) * np.exp(-t * 9.5) * 0.7
        + np.sin(2.0 * np.pi * hz * 2.0 * t) * np.exp(-t * 18.0) * 0.22
        + np.sin(2.0 * np.pi * hz * 3.0 * t) * np.exp(-t * 32.0) * 0.08
    )
    return sig * np.minimum(1.0, t / 0.002)


def sub_pulse(hz, dur=0.55):
    t = np.arange(int(dur * SR), dtype=np.float64) / SR
    sig = np.sin(2.0 * np.pi * hz * t) * 0.85 + np.sin(2.0 * np.pi * hz * 2.0 * t) * 0.18 * np.exp(-t * 6.0)
    env = np.minimum(1.0, t / 0.006) * np.exp(-t * 2.8)
    fade = np.minimum(1.0, np.maximum(0.0, (dur - t) / 0.03))
    return np.tanh(sig * 1.15) * env * fade


def precision_kick(dur=0.20):
    t = np.arange(int(dur * SR), dtype=np.float64) / SR
    freq = 44.0 + 98.0 * np.exp(-t * 42.0)
    ph = 2.0 * np.pi * np.cumsum(freq) / SR
    return np.tanh(np.sin(ph) * 1.2) * np.minimum(1.0, t / 0.002) * np.exp(-t * 16.0)


def escapement_tick(rng, dur=0.028, hi=True):
    """Swiss mechanical watch 4 Hz / 8 Hz ruby-pallet escapement micro-tick."""
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float64) / SR
    f1 = 3600.0 if hi else 2950.0
    f2 = 6200.0 if hi else 5100.0
    sig = (
        np.sin(2.0 * np.pi * f1 * t) * 0.50 * np.exp(-t * 140.0)
        + np.sin(2.0 * np.pi * f2 * t) * 0.32 * np.exp(-t * 210.0)
        + rng.standard_normal(n) * np.exp(-t * 320.0) * 0.18
    )
    return sig * np.minimum(1.0, t / 0.0005)


def string_pad(midis, dur=2.2):
    t = np.arange(int(dur * SR), dtype=np.float64) / SR
    sig = np.zeros_like(t)
    for m in midis:
        hz = m2hz(m)
        sig += np.sin(2.0 * np.pi * hz * t) * 0.48 + np.sin(2.0 * np.pi * hz * 1.003 * t) * 0.26 + np.sin(2.0 * np.pi * hz * 0.997 * t) * 0.26
    u = t / dur
    return (sig / max(1, len(midis))) * (np.maximum(0.0, np.sin(np.pi * u)) ** 0.85)


# --- Precision Engineering Foley ---

def foley_draft_line(rng, dur=0.55):
    """Subtle technical pen / laser drafting sweep."""
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float64) / SR
    u = t / dur
    raw = rng.standard_normal(n)
    hp = np.concatenate([[0.0, 0.0], np.diff(raw, n=2)]) * 0.45
    tone = np.sin(2.0 * np.pi * (1200.0 + 900.0 * u) * t) * 0.12
    return (hp * 0.55 + tone) * (np.maximum(0.0, np.sin(np.pi * u)) ** 1.3)


def foley_alert_ping(dur=0.22):
    """Restrained precision tolerance-out-of-spec two-tone ping (A5 -> F5)."""
    t = np.arange(int(dur * SR), dtype=np.float64) / SR
    hz = np.where(t < 0.09, 880.0, 698.46)
    ph = 2.0 * np.pi * np.cumsum(hz) / SR
    env = np.minimum(1.0, t / 0.003) * np.exp(-t * 14.0)
    return np.sin(ph) * env


def foley_metal_snap(rng, dur=0.09, pitch=1.0):
    """Machined titanium / steel precision assembly lock click."""
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float64) / SR
    s = (
        np.sin(2.0 * np.pi * 1480.0 * pitch * t) * 0.42 * np.exp(-t * 48.0)
        + np.sin(2.0 * np.pi * 3240.0 * pitch * t) * 0.34 * np.exp(-t * 80.0)
        + np.sin(2.0 * np.pi * 5400.0 * pitch * t) * 0.14 * np.exp(-t * 130.0)
        + rng.standard_normal(n) * np.exp(-t * 260.0) * 0.22
    )
    return s * np.minimum(1.0, t / 0.0008)


def foley_spec_lock_chime(dur=1.2):
    """Crystalline D-major harmonic triad when ±0.002 mm locks in spec!"""
    n = int(dur * SR)
    out = np.zeros(n, dtype=np.float64)
    for idx, m in enumerate([74, 78, 81, 86]):  # D5 F#5 A5 D6
        off = int(idx * 0.04 * SR)
        t = np.arange(n - off, dtype=np.float64) / SR
        hz = m2hz(m)
        s = np.sin(2.0 * np.pi * hz * t) * 0.65 + np.sin(2.0 * np.pi * hz * 2.0 * t) * 0.20 * np.exp(-t * 5.0)
        out[off:] += s * np.minimum(1.0, t / 0.003) * np.exp(-t * 2.8)
    return out / 3.5


def foley_vellum_wipe(rng, dur=1.25):
    """Smooth architectural drafting paper sweep during cyanotype -> vellum exposure wipe."""
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float64) / SR
    u = t / dur
    raw = rng.standard_normal(n)
    bp = (np.convolve(raw, np.ones(12) / 12, mode="same") - np.convolve(raw, np.ones(48) / 48, mode="same")) * 2.0
    return bp * (np.maximum(0.0, np.sin(np.pi * u)) ** 1.4) * 0.55


def foley_stamp_thud(rng, dur=0.18):
    """Solid crisp archival approval stamp thud."""
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float64) / SR
    low = np.sin(2.0 * np.pi * (95.0 - 45.0 * t) * t) * np.exp(-t * 28.0) * 0.75
    paper = rng.standard_normal(n) * np.exp(-t * 95.0) * 0.25
    return (low + paper) * np.minimum(1.0, t / 0.002)


def reverb(buf, wet=0.18):
    out = buf.copy()
    for d_s, g, c in [(0.026, 0.36, -0.30), (0.054, 0.24, 0.32), (0.092, 0.16, -0.22), (0.140, 0.10, 0.18)]:
        d = int(d_s * SR)
        if d < len(buf):
            dl = np.zeros_like(buf)
            dl[d:, 0] = buf[:-d, 0] * (1.0 - max(0.0, c)) + buf[:-d, 1] * max(0.0, c)
            dl[d:, 1] = buf[:-d, 1] * (1.0 + min(0.0, c)) + buf[:-d, 0] * abs(min(0.0, c))
            out += dl * (g * wet)
    return out


def normalize(buf, target_db=-17.4):
    fi, fo = int(0.015 * SR), int(0.95 * SR)
    buf[:fi] *= np.linspace(0.0, 1.0, fi)[:, None]
    buf[-fo:] *= np.linspace(1.0, 0.0, fo)[:, None]
    rms = float(np.sqrt(np.mean(buf ** 2) + 1e-12))
    buf *= (10.0 ** (target_db / 20.0)) / rms
    return 0.89 * np.tanh(buf / 0.89)


def save_wav(path, buf):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    pcm = np.clip(buf * 32767.0, -32768, 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


def main():
    rng = np.random.default_rng(3401)
    bgm = np.zeros((N, 2), dtype=np.float64)
    foley = np.zeros((N, 2), dtype=np.float64)

    arp = [0, 2, 4, 2, 3, 1, 4, 2]
    for b in range(TOTAL_BARS):
        tb = b * BAR
        # Modulate from taut D minor (Bars 0-8) -> luminous D major (Bars 9-15) after ±0.002 mm lock!
        is_major = (b >= 9)
        chords = MAJOR_CHORDS if is_major else MINOR_CHORDS
        basses = MAJOR_BASS if is_major else MINOR_BASS
        ch = chords[0] if b == 15 else chords[b % len(chords)]
        rt = basses[0] if b == 15 else basses[b % len(basses)]

        # Warm intimate felt piano voicing
        for j, m in enumerate(ch):
            add_stereo(bgm, tb + j * 0.025, felt_piano(m2hz(m), BAR * 0.96), 0.16 if b < 14 else 0.20, -0.25 + 0.125 * j)

        # Atmospheric string pad
        pad_g = 0.12 if b < 3 else (0.18 if b < 14 else 0.22)
        add_stereo(bgm, tb, string_pad([ch[0] - 12, ch[2], ch[3]], min(BAR * 1.15, DUR - tb)), pad_g, 0.0)

        # Signature Swiss mechanical escapement 8th-note micro-ticks (runs throughout, calms at Bar 15)
        if b < 15:
            steps_tick = 8 if b >= 2 else 4
            for k in range(steps_tick):
                tk = tb + k * (BAR / steps_tick)
                add_stereo(bgm, tk, escapement_tick(rng, 0.028, hi=(k % 2 == 0)), 0.15 if b < 13 else 0.10, -0.18 if k % 2 == 0 else 0.18)

        if b < 14:
            for s in range(8):
                ts = tb + s * (BEAT * 0.5)
                if b >= 1:
                    m = ch[arp[s] % len(ch)] + (12 if (b >= 6 and s in (2, 6)) else 0)
                    add_stereo(bgm, ts, precision_pluck(m2hz(m), BEAT * 0.72), 0.16 if b < 6 else 0.20, -0.32 + 0.64 * (s / 7.0))
                if b >= 2 and s in (0, 4):
                    add_stereo(bgm, ts, precision_kick(0.20), 0.36 if b >= 6 else 0.26, 0.0)
                if b >= 2 and s in (0, 3, 4, 6):
                    add_stereo(bgm, ts, sub_pulse(m2hz(rt), BEAT * 0.65), 0.24, 0.0)
        else:
            # Bars 14–15: Calm serene Dmaj9 resolution
            add_stereo(bgm, tb, sub_pulse(m2hz(38), min(BAR * 1.2, DUR - tb)), 0.24, 0.0)
            if b == 15:
                for j, m in enumerate([62, 66, 69, 73, 74]):  # D4 F#4 A4 C#5 D5
                    add_stereo(bgm, tb + j * 0.055, felt_piano(m2hz(m), 1.9), 0.20, -0.26 + 0.13 * j)

    # --- Story Frame-Synced Precision Engineering Foley ---
    # Act 1 (0–6s): Laser line-on drafting sweeps + REV A tolerance alert at t=3.20s!
    add_stereo(foley, 0.30, foley_draft_line(rng, 0.85), 0.24, -0.20)
    add_stereo(foley, 1.35, foley_draft_line(rng, 0.75), 0.22, 0.20)
    add_stereo(foley, 3.20, foley_alert_ping(0.26), 0.34, 0.0)
    add_stereo(foley, 3.65, foley_alert_ping(0.22), 0.22, 0.0)

    # Act 2 (6–12s): Orthographic views snap open + leader callout clicks
    add_stereo(foley, 6.05, foley_metal_snap(rng, 0.08, 0.85), 0.32, 0.0)
    add_stereo(foley, 7.20, foley_draft_line(rng, 0.65), 0.22, 0.25)
    add_stereo(foley, 9.00, foley_metal_snap(rng, 0.08, 1.15), 0.28, -0.15)

    # Act 3 (12–19s): 7-layer Z-axis explosion + micrometer calibration clicks + ±0.002 mm LOCK CHIME at t=17.50s!
    add_stereo(foley, 12.15, foley_vellum_wipe(rng, 0.90), 0.26, 0.0)
    for k in range(6):
        add_stereo(foley, 15.20 + k * 0.34, foley_metal_snap(rng, 0.06, 0.95 + 0.08 * k), 0.22, -0.25 + 0.10 * k)
    add_stereo(foley, 17.50, foley_spec_lock_chime(1.35), 0.40, 0.0)

    # Act 4 (19–25s): 7 exploded layers sequentially snap back into precision mesh + torque lock at 23.1s!
    for k in range(6):
        add_stereo(foley, 19.35 + k * 0.50, foley_metal_snap(rng, 0.09, 0.82 + 0.09 * k), 0.34, -0.20 + 0.08 * k)
    add_stereo(foley, 23.10, foley_metal_snap(rng, 0.11, 1.35), 0.38, 0.0)
    add_stereo(foley, 23.18, foley_spec_lock_chime(1.0), 0.26, 0.0)

    # Act 5 (25–32s): Cyanotype -> Archival Vellum exposure wipe (25.4s) + APPROVED stamp thud (27.6s)!
    add_stereo(foley, 25.40, foley_vellum_wipe(rng, 1.30), 0.34, 0.0)
    add_stereo(foley, 27.60, foley_stamp_thud(rng, 0.20), 0.42, 0.24)

    bgm = reverb(bgm, 0.18)
    foley = reverb(foley, 0.14)

    out_dir = os.path.dirname(os.path.abspath(__file__))
    p_m = os.path.join(out_dir, "style34_blueprint_cad_master.wav")
    p_b = os.path.join(out_dir, "style34_blueprint_cad_bgm_only.wav")
    m_buf = normalize(bgm + foley * 0.88, -17.4)
    b_buf = normalize(bgm.copy(), -17.4)
    save_wav(p_m, m_buf)
    save_wav(p_b, b_buf)
    for lbl, p, a in [("Master", p_m, m_buf), ("BGM-Only", p_b, b_buf)]:
        rms = 20.0 * np.log10(float(np.sqrt(np.mean(a ** 2) + 1e-12)))
        pk = 20.0 * np.log10(float(np.max(np.abs(a)) + 1e-12))
        print(f"{lbl:8s}: {p} | RMS={rms:.2f} dB | Peak={pk:.2f} dBFS")


if __name__ == "__main__":
    main()
