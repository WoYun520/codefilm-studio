#!/usr/bin/env python3
"""
Style 33 — Inflatable Ceramic 3D (Airbnb / Spline Tactile Soft-Body)
Warm F-major Rhodes + Wooden Marimba + Brushed Percussion studio soundtrack
layered with frame-accurate pneumatic inflation, elastic silicone bounce,
and matte bisque ceramic clack foley.

Outputs two loudness-matched 48 kHz stereo PCM16 WAV masters (-17.4 dB RMS):
  - style33_inflatable_ceramic_master.wav (Music + Tactile Foley)
  - style33_inflatable_ceramic_bgm_only.wav (Clean Music Bed)
"""
import os
import wave
import numpy as np

SR = 48000
BPM = 120.0
BEAT = 60.0 / BPM       # 0.500s (30 frames @ 60fps)
BAR = 4.0 * BEAT        # 2.000s (120 frames @ 60fps)
TOTAL_BARS = 16
DUR = TOTAL_BARS * BAR  # 32.000s (1,920 frames @ 60fps)
N = int(round(DUR * SR))

# F Major scale MIDI notes (warm, luminous, boutique product tone)
# Chords (2 bars each or 1 bar each): Fmaj9 -> Dm9 -> Bbmaj7 -> C13sus4
CHORDS = [
    [53, 57, 60, 64, 67],  # Fmaj9  (F3 A3 C4 E4 G4)
    [50, 53, 57, 60, 64],  # Dm9    (D3 F3 A3 C4 E4)
    [46, 50, 53, 57, 60],  # Bbmaj9 (Bb2 D3 F3 A3 C4)
    [48, 53, 55, 58, 62],  # C11/9  (C3 F3 G3 Bb3 D4)
]
BASS_ROOTS = [41, 38, 34, 36]  # F2, D2, Bb1, C2


def m2hz(m: float) -> float:
    return 440.0 * (2.0 ** ((m - 69.0) / 12.0))


def add_stereo(buf: np.ndarray, t0: float, sig: np.ndarray, gain: float = 1.0, pan: float = 0.0):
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


# --- Warm Studio Instruments ---

def rhodes_note(hz: float, dur: float = 2.0):
    t = np.arange(int(dur * SR), dtype=np.float64) / SR
    # Classic tine + warm bell bark + mellow body
    tine = np.sin(2.0 * np.pi * hz * 7.0 * t) * np.exp(-t * 32.0) * 0.10
    bark = np.sin(2.0 * np.pi * hz * 3.0 * t) * np.exp(-t * 7.5) * 0.14
    body = (
        np.sin(2.0 * np.pi * hz * t) * 0.72
        + np.sin(2.0 * np.pi * hz * 2.0 * t) * 0.20 * np.exp(-t * 2.8)
    )
    trem = 1.0 + 0.055 * np.sin(2.0 * np.pi * 4.0 * t)
    env = np.minimum(1.0, t / 0.008) * np.exp(-t * 1.15)
    fade = np.minimum(1.0, np.maximum(0.0, (dur - t) / 0.08))
    return (body + bark + tine) * trem * env * fade


def marimba_note(hz: float, dur: float = 0.55):
    t = np.arange(int(dur * SR), dtype=np.float64) / SR
    f1 = np.sin(2.0 * np.pi * hz * t) * np.exp(-t * 8.2)
    f4 = np.sin(2.0 * np.pi * hz * 3.985 * t) * np.exp(-t * 28.0) * 0.24
    mallet = np.sin(2.0 * np.pi * hz * 2.0 * t) * np.exp(-t * 72.0) * 0.14
    return (f1 + f4 + mallet) * np.minimum(1.0, t / 0.002)


def warm_bass(hz: float, dur: float = 0.50):
    t = np.arange(int(dur * SR), dtype=np.float64) / SR
    sig = (
        np.sin(2.0 * np.pi * hz * t) * 0.82
        + np.sin(2.0 * np.pi * hz * 2.0 * t) * 0.22 * np.exp(-t * 5.0)
    )
    env = np.minimum(1.0, t / 0.008) * np.exp(-t * 2.6)
    fade = np.minimum(1.0, np.maximum(0.0, (dur - t) / 0.03))
    return np.tanh(sig * 1.15) * env * fade


def soft_kick(dur: float = 0.20):
    t = np.arange(int(dur * SR), dtype=np.float64) / SR
    freq = 44.0 + 96.0 * np.exp(-t * 38.0)
    phase = 2.0 * np.pi * np.cumsum(freq) / SR
    env = np.minimum(1.0, t / 0.003) * np.exp(-t * 15.0)
    return np.tanh(np.sin(phase) * 1.25) * env


def brush_shaker(rng, dur: float = 0.075, accent: bool = False):
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float64) / SR
    noise = rng.standard_normal(n)
    hp = np.concatenate([[0.0, 0.0], np.diff(noise, n=2)]) * 0.42
    env = np.minimum(1.0, t / 0.006) * np.exp(-t * (26.0 if accent else 46.0))
    return hp * env


def wood_rim(rng, dur: float = 0.05):
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float64) / SR
    tone = np.sin(2.0 * np.pi * 840.0 * t) * 0.65 + np.sin(2.0 * np.pi * 1720.0 * t) * 0.35
    tick = rng.standard_normal(n) * np.exp(-t * 140.0) * 0.16
    return (tone * np.exp(-t * 62.0) + tick) * np.minimum(1.0, t / 0.001)


def warm_pad(midis, dur: float = 2.2):
    t = np.arange(int(dur * SR), dtype=np.float64) / SR
    sig = np.zeros_like(t)
    for m in midis:
        hz = m2hz(m)
        sig += (
            np.sin(2.0 * np.pi * hz * t) * 0.50
            + np.sin(2.0 * np.pi * hz * 1.0025 * t) * 0.25
            + np.sin(2.0 * np.pi * hz * 0.9975 * t) * 0.25
        )
    u = t / dur
    env = np.maximum(0.0, np.sin(np.pi * u)) ** 0.85
    return (sig / max(1, len(midis))) * env


# --- Tactile Soft-Body & Ceramic Foley ---

def foley_inflate_puff(rng, dur: float = 0.55, f_lo: float = 160.0, f_hi: float = 420.0):
    """Pneumatic air-cushion inflation whoosh + rising hollow rubber resonance."""
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float64) / SR
    u = t / dur
    # Smoothly band-shaped air rush (difference of moving averages)
    raw = rng.standard_normal(n)
    k1, k2 = 12, 48
    ma1 = np.convolve(raw, np.ones(k1) / k1, mode="same")
    ma2 = np.convolve(raw, np.ones(k2) / k2, mode="same")
    air = (ma1 - ma2) * 2.2
    air_env = (np.maximum(0.0, np.sin(np.pi * u)) ** 1.4) * (1.0 - 0.35 * u)
    # Hollow rubber inflation pitch swell
    freq = f_lo + (f_hi - f_lo) * (u ** 0.7)
    phase = 2.0 * np.pi * np.cumsum(freq) / SR
    hollow = np.sin(phase) * (np.maximum(0.0, np.sin(np.pi * u)) ** 1.6) * 0.32
    return air * air_env * 0.45 + hollow


def foley_silicone_bounce(dur: float = 0.24, base_hz: float = 118.0):
    """Elastic squash-and-stretch silicone bounce thump (pitch dips then springs up)."""
    t = np.arange(int(dur * SR), dtype=np.float64) / SR
    # Rubber squash dip -> rebound chirp
    freq = base_hz * (0.72 + 0.55 * (1.0 - np.exp(-t * 28.0)) + 0.35 * np.exp(-t * 55.0))
    phase = 2.0 * np.pi * np.cumsum(freq) / SR
    body = np.sin(phase) * 0.8 + np.sin(phase * 2.0) * 0.22 * np.exp(-t * 22.0)
    env = np.minimum(1.0, t / 0.003) * np.exp(-t * 16.5)
    return np.tanh(body * 1.1) * env


def foley_ceramic_clack(rng, dur: float = 0.085, pitch_scale: float = 1.0):
    """Matte bisque porcelain soft tactile clack (warm hollow ceramic modes)."""
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float64) / SR
    f1 = 760.0 * pitch_scale
    f2 = 1860.0 * pitch_scale
    f3 = 3120.0 * pitch_scale
    sig = (
        np.sin(2.0 * np.pi * f1 * t) * 0.52 * np.exp(-t * 52.0)
        + np.sin(2.0 * np.pi * f2 * t) * 0.34 * np.exp(-t * 78.0)
        + np.sin(2.0 * np.pi * f3 * t) * 0.14 * np.exp(-t * 120.0)
    )
    tap = rng.standard_normal(n) * np.exp(-t * 240.0) * 0.12
    return (sig + tap) * np.minimum(1.0, t / 0.001)


def foley_metaball_merge(dur: float = 0.48, midi_a: int = 65, midi_b: int = 72):
    """Velvety harmonic F-major dyad swell when clay spheres smoothly fuse."""
    t = np.arange(int(dur * SR), dtype=np.float64) / SR
    u = t / dur
    hz_a = m2hz(midi_a)
    hz_b = m2hz(midi_b)
    freq = hz_a + (hz_b - hz_a) * (0.5 - 0.5 * np.cos(np.pi * u))
    phase = 2.0 * np.pi * np.cumsum(freq) / SR
    env = np.maximum(0.0, np.sin(np.pi * u)) ** 1.35
    return (np.sin(phase) * 0.65 + np.sin(2.0 * np.pi * hz_b * t) * 0.35 * u) * env


def foley_soft_pop(midi_note: int = 77, dur: float = 0.14):
    """Playful bubbly ceramic UI pop (in F major)."""
    t = np.arange(int(dur * SR), dtype=np.float64) / SR
    hz = m2hz(midi_note)
    freq = hz * (0.65 + 0.35 * (1.0 - np.exp(-t * 60.0)))
    phase = 2.0 * np.pi * np.cumsum(freq) / SR
    env = np.minimum(1.0, t / 0.002) * np.exp(-t * 28.0)
    return np.sin(phase) * env


def studio_reverb(buf: np.ndarray, wet: float = 0.18):
    out = buf.copy()
    taps = [
        (0.024, 0.40, -0.32),
        (0.047, 0.28, 0.34),
        (0.083, 0.18, -0.25),
        (0.129, 0.12, 0.22),
    ]
    for delay_s, g, cross in taps:
        d = int(delay_s * SR)
        if d < len(buf):
            delayed = np.zeros_like(buf)
            delayed[d:, 0] = buf[:-d, 0] * (1.0 - max(0.0, cross)) + buf[:-d, 1] * max(0.0, cross)
            delayed[d:, 1] = buf[:-d, 1] * (1.0 + min(0.0, cross)) + buf[:-d, 0] * abs(min(0.0, cross))
            out += delayed * (g * wet)
    return out


def normalize_master(buf: np.ndarray, target_rms_db: float = -17.4):
    fi = int(0.015 * SR)
    fo = int(0.95 * SR)
    buf[:fi] *= np.linspace(0.0, 1.0, fi)[:, None]
    buf[-fo:] *= np.linspace(1.0, 0.0, fo)[:, None]
    rms = float(np.sqrt(np.mean(buf ** 2) + 1e-12))
    target = 10.0 ** (target_rms_db / 20.0)
    buf *= target / rms
    buf = 0.89 * np.tanh(buf / 0.89)
    return buf


def save_wav(path: str, buf: np.ndarray):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    pcm = np.clip(buf * 32767.0, -32768, 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


def build():
    rng = np.random.default_rng(3301)
    bgm = np.zeros((N, 2), dtype=np.float64)

    # 16-bar boutique warm Rhodes + Marimba + brushed groove
    mel_idx = [0, 2, 4, 3, 2, 1, 4, 2]
    for b in range(TOTAL_BARS):
        tb = b * BAR
        ch = CHORDS[0] if b == 15 else CHORDS[b % len(CHORDS)]
        root = BASS_ROOTS[0] if b == 15 else BASS_ROOTS[b % len(BASS_ROOTS)]

        # Energy arc: Bars 0-1 Intro | Bars 2-5 Warm Groove | Bars 6-13 Full Joyful Flow | Bars 14-15 Calm Resolve
        if b < 2:
            act = 0
        elif b < 6:
            act = 1
        elif b < 14:
            act = 2
        else:
            act = 3

        # Warm rolled Rhodes chord on Beat 0 (and light comp on Beat 2.5 in active bars)
        for j, m in enumerate(ch):
            add_stereo(bgm, tb + j * 0.022, rhodes_note(m2hz(m), BAR * 0.96), 0.14 if act == 0 else 0.17, -0.26 + 0.13 * j)
        if act in (1, 2):
            for j, m in enumerate(ch[1:]):
                add_stereo(bgm, tb + 2.5 * BEAT + j * 0.014, rhodes_note(m2hz(m), BEAT * 1.4), 0.095, 0.22 - 0.14 * j)

        # Warm soft sub-pad cushion
        if act >= 1:
            pad_dur = BAR * (1.25 if act == 3 else 1.05)
            add_stereo(bgm, tb, warm_pad([ch[0] - 12, ch[2], ch[3]], min(pad_dur, DUR - tb)), 0.12 if act == 1 else 0.16, 0.0)

        if act < 3:
            # Playful marimba ostinato (8th notes)
            for s in range(8):
                ts = tb + s * (BEAT * 0.5)
                if act == 0 and s not in (0, 3, 6):
                    continue
                m = ch[mel_idx[s] % len(ch)] + (12 if (act == 2 and s in (2, 6)) else 0)
                pan = -0.34 + 0.68 * (s / 7.0)
                g_m = 0.14 if act == 0 else (0.19 if act == 1 else 0.22)
                add_stereo(bgm, ts, marimba_note(m2hz(m), BEAT * 0.95), g_m, pan)

                # Soft studio bass
                if act >= 1 and s in (0, 3, 4, 6):
                    bm = root + (7 if s == 6 else 0)
                    add_stereo(bgm, ts, warm_bass(m2hz(bm), BEAT * 0.65), 0.23 if act == 2 else 0.18, -0.05)

                # Pillowy studio kick & brushed shaker/wood rim
                if act >= 1 and s in (0, 4):
                    add_stereo(bgm, ts, soft_kick(0.20), 0.36 if act == 2 else 0.26, 0.0)
                if act >= 1 and s in (2, 6):
                    add_stereo(bgm, ts, wood_rim(rng, 0.05), 0.17 if act == 2 else 0.12, 0.16)
                if act == 2:
                    add_stereo(bgm, ts, brush_shaker(rng, 0.07, accent=(s % 2 == 1)), 0.14, -0.28 if s % 2 else 0.28)
        else:
            # Bars 14-15: Warm acoustic resolve
            if b == 14:
                add_stereo(bgm, tb, soft_kick(0.22), 0.22, 0.0)
                add_stereo(bgm, tb, warm_bass(m2hz(root), BAR * 0.95), 0.20, 0.0)
                for j, m in enumerate(ch):
                    add_stereo(bgm, tb + 2.0 * BEAT + j * 0.08, marimba_note(m2hz(m + 12), 1.4), 0.18, -0.30 + 0.15 * j)
            else:
                # Final Fmaj9 glowing bloom
                add_stereo(bgm, tb, warm_bass(m2hz(41), min(BAR, DUR - tb)), 0.22, 0.0)
                for j, m in enumerate([65, 69, 72, 76, 79]):  # F4 A4 C5 E5 G5
                    add_stereo(bgm, tb + j * 0.055, marimba_note(m2hz(m), 1.8), 0.20, -0.28 + 0.14 * j)

    bgm = studio_reverb(bgm, wet=0.20)

    # --- Frame-Synced Tactile Foley Layer (Strictly in F Major) ---
    foley = np.zeros((N, 2), dtype=np.float64)

    # Shot 1 (0.0–4.0s): Flat tile -> pneumatic pillow inflation at t=0.55s & elastic settle at t=1.50s
    add_stereo(foley, 0.55, foley_inflate_puff(rng, 0.75, 145.0, 390.0), 0.34, 0.0)
    add_stereo(foley, 1.30, foley_silicone_bounce(0.26, 112.0), 0.28, 0.0)
    add_stereo(foley, 2.50, foley_soft_pop(77, 0.15), 0.22, -0.18)

    # Shot 2 (4.0–8.0s): Three clay objects drop & squish at 4.25s, 5.00s, 5.75s
    for td, bhz, pan, ps in [(4.28, 128.0, -0.32, 0.95), (5.02, 108.0, 0.0, 1.05), (5.78, 142.0, 0.32, 1.15)]:
        add_stereo(foley, td, foley_silicone_bounce(0.24, bhz), 0.34, pan)
        add_stereo(foley, td + 0.02, foley_ceramic_clack(rng, 0.08, ps), 0.22, pan)
        add_stereo(foley, td + 0.24, foley_silicone_bounce(0.16, bhz * 1.18), 0.16, pan)

    # Shot 3 (8.0–12.0s): Biomorphic metaball clay fusion swells at 8.4s, 9.6s, 10.8s
    add_stereo(foley, 8.35, foley_metaball_merge(0.55, 65, 72), 0.28, -0.20)
    add_stereo(foley, 9.55, foley_metaball_merge(0.55, 69, 77), 0.30, 0.20)
    add_stereo(foley, 10.75, foley_inflate_puff(rng, 0.60, 180.0, 440.0), 0.26, 0.0)

    # Shot 4 (12.0–16.0s): 3 bespoke 3D icons pop forward on beats 12.25s, 13.25s, 14.25s
    for ti, note, pan, ps in [(12.25, 72, -0.36, 0.92), (13.25, 76, 0.0, 1.04), (14.25, 79, 0.36, 1.14)]:
        add_stereo(foley, ti, foley_soft_pop(note, 0.16), 0.28, pan)
        add_stereo(foley, ti + 0.04, foley_ceramic_clack(rng, 0.08, ps), 0.20, pan)

    # Shot 5 (16.0–20.0s): Soft-box studio light sweep warm air shimmer
    add_stereo(foley, 16.20, foley_inflate_puff(rng, 0.90, 120.0, 260.0), 0.20, -0.30)
    add_stereo(foley, 18.00, foley_metaball_merge(0.65, 69, 76), 0.22, 0.25)

    # Shot 6 (20.0–24.0s): Tactile UI dock key press (20.85s) + toggle flip (22.15s) + badge puff (22.50s)
    add_stereo(foley, 20.85, foley_ceramic_clack(rng, 0.09, 0.88), 0.34, -0.22)
    add_stereo(foley, 20.88, foley_silicone_bounce(0.18, 130.0), 0.26, -0.22)
    add_stereo(foley, 22.15, foley_ceramic_clack(rng, 0.08, 1.22), 0.32, 0.25)
    add_stereo(foley, 22.38, foley_inflate_puff(rng, 0.42, 200.0, 480.0), 0.28, 0.25)
    add_stereo(foley, 22.55, foley_soft_pop(81, 0.15), 0.26, 0.28)

    # Shot 7 (24.0–28.0s): 3x3 ceramic gallery wave cascade pops
    for idx_g, note in enumerate([69, 72, 74, 76, 77, 79, 81, 84]):
        tg = 24.20 + idx_g * 0.25
        pan = -0.38 + 0.76 * (idx_g / 7.0)
        add_stereo(foley, tg, foley_soft_pop(note, 0.13), 0.18, pan)
        add_stereo(foley, tg + 0.015, foley_ceramic_clack(rng, 0.06, 0.9 + 0.05 * idx_g), 0.14, pan)

    # Shot 8 (28.0–32.0s): Finale 3-pebble settle & gentle ceramic rest
    add_stereo(foley, 28.15, foley_inflate_puff(rng, 0.70, 150.0, 320.0), 0.22, 0.0)
    add_stereo(foley, 29.00, foley_silicone_bounce(0.24, 115.0), 0.24, -0.15)
    add_stereo(foley, 29.50, foley_ceramic_clack(rng, 0.09, 1.0), 0.20, 0.12)
    add_stereo(foley, 30.00, foley_metaball_merge(0.85, 72, 77), 0.24, 0.0)

    foley = studio_reverb(foley, wet=0.14)

    out_dir = os.path.dirname(os.path.abspath(__file__))
    bgm_only = normalize_master(bgm.copy(), -17.4)
    master = normalize_master(bgm + foley * 0.85, -17.4)

    p_master = os.path.join(out_dir, "style33_inflatable_ceramic_master.wav")
    p_bgm = os.path.join(out_dir, "style33_inflatable_ceramic_bgm_only.wav")
    save_wav(p_master, master)
    save_wav(p_bgm, bgm_only)

    for label, path, arr in [("Master", p_master, master), ("BGM-Only", p_bgm, bgm_only)]:
        rms_db = 20.0 * np.log10(float(np.sqrt(np.mean(arr ** 2) + 1e-12)))
        peak_db = 20.0 * np.log10(float(np.max(np.abs(arr)) + 1e-12))
        print(f"{label:8s}: {path} | RMS={rms_db:.2f} dB | Peak={peak_db:.2f} dBFS")


if __name__ == "__main__":
    build()
