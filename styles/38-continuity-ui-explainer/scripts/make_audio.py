#!/usr/bin/env python3
"""
Continuity● Flagship Bilibili/YouTube Explainer — 3-Movement Studio Score & Tactile UI Foley.
Movement I  (Editorial Chapters 01-03): Warm G-Major Rhodes + soft finger-groove + acoustic pluck (112 BPM)
Movement II (Optical Theater / Hardware / AI Lab — Ch 04-05): Deep atmospheric Em9 analog sub-pad +
            shimmering glass celesta + crisp minimal pulse
Movement III (Install / Cheat Sheet / Outro — Ch 06): Uplifting G-Major Rhodes resolution + bell harmonics
Paired with 50+ exact timeline-synced UI micro-foley hits, smooth -8.5 dB speech ducking,
and broadcast -17.0 dB RMS mastering (dual outputs: full master + BGM-only).
"""
import json
import os
import subprocess
import wave
import numpy as np

SR = 48000
BASE = os.path.dirname(os.path.abspath(__file__))
AUDIO_DIR = os.path.join(BASE, "audio")


def decode_mp3(path: str) -> np.ndarray:
    raw = subprocess.check_output([
        "ffmpeg", "-v", "error", "-i", path,
        "-ar", str(SR), "-ac", "2", "-f", "s16le", "-c:a", "pcm_s16le", "-",
    ])
    return np.frombuffer(raw, dtype=np.int16).reshape(-1, 2).astype(np.float64) / 32768.0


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


# --- Studio Instruments ---

def studio_rhodes(hz, dur=2.2):
    t = np.arange(int(dur * SR), dtype=np.float64) / SR
    trem = 1.0 + 0.04 * np.sin(2.0 * np.pi * 3.8 * t)
    sig = (
        np.sin(2.0 * np.pi * hz * t) * 0.72
        + np.sin(2.0 * np.pi * hz * 2.0 * t) * 0.19 * np.exp(-t * 3.2)
        + np.sin(2.0 * np.pi * hz * 3.0 * t) * 0.06 * np.exp(-t * 8.5)
    ) * trem
    env = np.minimum(1.0, t / 0.012) * np.exp(-t * 1.05)
    fade = np.minimum(1.0, np.maximum(0.0, (dur - t) / 0.10))
    return sig * env * fade


def optical_glass_pad(hz, dur=4.2):
    """Lush detuned analog/glass pad for Pitch-Black Optical Theater chapters."""
    t = np.arange(int(dur * SR), dtype=np.float64) / SR
    sig = (
        np.sin(2.0 * np.pi * hz * t) * 0.48
        + np.sin(2.0 * np.pi * hz * 1.003 * t + 0.4) * 0.34
        + np.sin(2.0 * np.pi * hz * 0.997 * t + 1.1) * 0.34
        + np.sin(2.0 * np.pi * hz * 2.0 * t) * 0.10 * (0.6 + 0.4 * np.sin(2.0 * np.pi * 0.4 * t))
    )
    atk = np.minimum(1.0, t / 0.65)
    rel = np.minimum(1.0, np.maximum(0.0, (dur - t) / 0.85))
    return sig * atk * rel


def glass_celesta(hz, dur=1.4):
    """Crystalline optical harmonic ping for shader / AI agent sections."""
    t = np.arange(int(dur * SR), dtype=np.float64) / SR
    sig = (
        np.sin(2.0 * np.pi * hz * t) * 0.65
        + np.sin(2.0 * np.pi * hz * 2.756 * t) * 0.16 * np.exp(-t * 7.0)
        + np.sin(2.0 * np.pi * hz * 4.0 * t) * 0.08 * np.exp(-t * 11.0)
    )
    return sig * np.minimum(1.0, t / 0.005) * np.exp(-t * 2.4)


def warm_pluck(hz, dur=0.45):
    t = np.arange(int(dur * SR), dtype=np.float64) / SR
    sig = np.sin(2.0 * np.pi * hz * t) * 0.78 + np.sin(2.0 * np.pi * hz * 2.0 * t) * 0.20 * np.exp(-t * 13.0)
    return sig * np.minimum(1.0, t / 0.003) * np.exp(-t * 7.2)


def soft_bass(hz, dur=0.75):
    t = np.arange(int(dur * SR), dtype=np.float64) / SR
    return np.tanh(np.sin(2.0 * np.pi * hz * t) * 1.15) * np.minimum(1.0, t / 0.015) * np.exp(-t * 2.2)


def soft_kick(dur=0.16, deep=False):
    t = np.arange(int(dur * SR), dtype=np.float64) / SR
    f0 = 40.0 if deep else 48.0
    freq = f0 + 78.0 * np.exp(-t * 42.0)
    ph = 2.0 * np.pi * np.cumsum(freq) / SR
    return np.tanh(np.sin(ph) * 1.15) * np.minimum(1.0, t / 0.003) * np.exp(-t * (15.0 if deep else 19.0))


def light_shaker(rng, dur=0.055):
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float64) / SR
    noise = rng.standard_normal(n)
    hp = np.concatenate([[0.0, 0.0], np.diff(noise, n=2)]) * 0.36
    return hp * np.exp(-t * 58.0) * np.minimum(1.0, t / 0.003)


def soft_rim(rng, dur=0.035):
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float64) / SR
    s = np.sin(2.0 * np.pi * 820.0 * t) * np.exp(-t * 95.0) * 0.6 + rng.standard_normal(n) * np.exp(-t * 180.0) * 0.25
    return s * np.minimum(1.0, t / 0.001)


# --- Tactile Continuity● UI Micro-Foley ---

def foley_elastic_pop(pitch=1.0):
    dur = 0.12
    t = np.arange(int(dur * SR), dtype=np.float64) / SR
    freq = (340.0 + 540.0 * (1.0 - np.exp(-t * 28.0))) * pitch
    ph = 2.0 * np.pi * np.cumsum(freq) / SR
    return np.sin(ph) * np.minimum(1.0, t / 0.004) * np.exp(-t * 30.0)


def foley_magnetic_click(rng, pitch=1.0):
    dur = 0.045
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float64) / SR
    s = np.sin(2.0 * np.pi * 1180.0 * pitch * t) * np.exp(-t * 115.0) * 0.65 + rng.standard_normal(n) * np.exp(-t * 210.0) * 0.22
    return s * np.minimum(1.0, t / 0.0008)


def foley_braun_toggle(rng):
    """Distinctive 2-stage mechanical Braun physical switch clack + detent."""
    dur = 0.11
    n = int(dur * SR)
    out = np.zeros(n, dtype=np.float64)
    c1 = foley_magnetic_click(rng, 0.72)
    c2 = foley_magnetic_click(rng, 1.38)
    out[:len(c1)] += c1 * 0.75
    off = int(0.038 * SR)
    out[off:off + len(c2)] += c2 * 0.95
    return out


def foley_glass_curtain(rng, dur=0.46):
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float64) / SR
    u = t / dur
    noise = rng.standard_normal(n)
    bp = (np.convolve(noise, np.ones(10) / 10, mode="same") - np.convolve(noise, np.ones(42) / 42, mode="same")) * 2.3
    shimmer = np.sin(2.0 * np.pi * (587.33 + 330.0 * u) * t) * 0.14
    return (bp * 0.42 + shimmer) * (np.sin(np.pi * u) ** 1.2)


def foley_led_matrix_blip(pitch=1.0):
    """Crisp 1-bit hardware micro-blip (Nothing Phone / Teenage Engineering)."""
    dur = 0.06
    t = np.arange(int(dur * SR), dtype=np.float64) / SR
    s = np.sin(2.0 * np.pi * 1568.0 * pitch * t) * 0.65 + np.sin(2.0 * np.pi * 3136.0 * pitch * t) * 0.25
    return s * np.minimum(1.0, t / 0.002) * np.exp(-t * 58.0)


def foley_odometer_roll(rng, ticks=8):
    dur = ticks * 0.055 + 0.06
    out = np.zeros(int(dur * SR), dtype=np.float64)
    for i in range(ticks):
        i0 = int(i * 0.052 * SR)
        tk = foley_magnetic_click(rng, 0.88 + i * 0.06)
        k = min(len(tk), len(out) - i0)
        if k > 0:
            out[i0:i0 + k] += tk[:k] * (0.68 + 0.04 * i)
    return out


def foley_typing_burst(rng, count=14, step=0.065):
    dur = count * step + 0.08
    out = np.zeros(int(dur * SR), dtype=np.float64)
    for i in range(count):
        i0 = int((i * step + rng.uniform(-0.007, 0.007)) * SR)
        i0 = max(0, i0)
        tk = foley_magnetic_click(rng, rng.uniform(0.84, 1.24))
        k = min(len(tk), len(out) - i0)
        if k > 0:
            out[i0:i0 + k] += tk[:k] * rng.uniform(0.50, 0.82)
    return out


def foley_chime_resolve():
    dur = 0.72
    t = np.arange(int(dur * SR), dtype=np.float64) / SR
    s1 = np.sin(2.0 * np.pi * 783.99 * t) * np.exp(-t * 4.5) * 0.45
    s2 = np.sin(2.0 * np.pi * 987.77 * t) * np.exp(-np.maximum(0.0, t - 0.07) * 4.2) * (t >= 0.07) * 0.45
    s3 = np.sin(2.0 * np.pi * 1174.66 * t) * np.exp(-np.maximum(0.0, t - 0.14) * 3.8) * (t >= 0.14) * 0.40
    return (s1 + s2 + s3) * np.minimum(1.0, t / 0.005)


def foley_camera_shutter(rng):
    """Subtle clean screenshot shutter click for Cheat Sheet."""
    dur = 0.09
    n = int(dur * SR)
    out = np.zeros(n, dtype=np.float64)
    s1 = foley_magnetic_click(rng, 1.45)
    s2 = foley_magnetic_click(rng, 0.95)
    out[:len(s1)] += s1 * 0.8
    off = int(0.032 * SR)
    out[off:off + len(s2)] += s2 * 0.7
    return out


def foley_error_buzz():
    """Brief low muted thud for Default AI 0ms bug callout."""
    dur = 0.13
    t = np.arange(int(dur * SR), dtype=np.float64) / SR
    return (np.sin(2.0 * np.pi * 145.0 * t) * 0.55 + np.sin(2.0 * np.pi * 158.0 * t) * 0.45) * np.minimum(1.0, t / 0.004) * np.exp(-t * 22.0)


def write_wav(path: str, buf: np.ndarray):
    pcm = (np.clip(buf, -0.985, 0.985) * 32767.0).astype(np.int16)
    with wave.open(path, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm.tobytes())


def main():
    with open(os.path.join(BASE, "episode.json"), encoding="utf-8") as f:
        ep = json.load(f)

    gap = float(ep.get("gap_sec", 0.42))
    intro_pad = float(ep.get("intro_pad", 0.65))
    outro_pad = float(ep.get("outro_pad", 1.60))

    seg_audios = []
    timeline = []
    t_cur = intro_pad

    for seg in ep["segments"]:
        sid = seg["id"]
        mp3_path = os.path.join(AUDIO_DIR, f"vo_{sid}.mp3")
        word_path = os.path.join(AUDIO_DIR, f"vo_{sid}_words.json")
        wav = decode_mp3(mp3_path)
        dur = len(wav) / SR
        words = []
        if os.path.exists(word_path):
            with open(word_path, encoding="utf-8") as wf:
                raw_w = json.load(wf)
                w_list = raw_w.get("words", raw_w) if isinstance(raw_w, dict) else raw_w
                for w in w_list:
                    off = float(w.get("offset_s", w.get("start", 0.0)))
                    wd = float(w.get("duration_s", max(0.05, float(w.get("end", off + 0.1)) - off)))
                    words.append({"text": w["text"], "start": off, "end": off + wd})

        t_start = t_cur
        t_end = t_start + dur
        seg_audios.append((t_start, wav))
        timeline.append({
            "id": sid,
            "chapter": seg["chapter"],
            "theme": seg.get("theme", "light"),
            "start": round(t_start, 4),
            "end": round(t_end, 4),
            "dur": round(dur, 4),
            "vo_text": seg["vo_text"],
            "en_sub": seg["en_sub"],
            "keywords": seg.get("keywords", []),
            "words": [
                {
                    "text": w["text"],
                    "start": round(t_start + w["start"], 4),
                    "end": round(t_start + w["end"], 4),
                }
                for w in words
            ],
        })
        t_cur = t_end + gap

    total_dur = round(t_cur - gap + outro_pad, 3)
    n_samples = int(round(total_dur * SR))
    print(f"Total timeline duration: {total_dur:.2f}s ({int(round(total_dur * 60))} frames @ 60fps)")

    # Lookup chapter transition timestamps for 3-movement BGM evolution
    seg_by_id = {s["id"]: s for s in timeline}
    t_dark_start = seg_by_id["s10_optics_lens"]["start"] - 0.35
    t_resolve_start = seg_by_id["s16_odometer_install"]["start"] - 0.30

    # --- 1. Voiceover Track + Smooth Speech Ducking Envelope ---
    vo_buf = np.zeros((n_samples, 2), dtype=np.float64)
    speech_env = np.zeros(n_samples, dtype=np.float64)
    for t0, wav in seg_audios:
        i0 = int(round(t0 * SR))
        k = min(len(wav), n_samples - i0)
        vo_buf[i0:i0 + k] += wav[:k] * 1.08
        mono_abs = np.abs(wav[:k, 0]) + np.abs(wav[:k, 1])
        speech_env[i0:i0 + k] = np.maximum(speech_env[i0:i0 + k], mono_abs)

    win = int(0.14 * SR)
    smooth_speech = np.convolve(speech_env, np.ones(win) / win, mode="same")
    speech_gate = np.clip((smooth_speech - 0.015) / 0.06, 0.0, 1.0)
    duck_gain = 1.0 - 0.62 * speech_gate  # ~ -8.4 dB during speech

    # --- 2. Three-Movement Studio BGM (112 BPM) ---
    rng = np.random.default_rng(202612)
    bgm = np.zeros((n_samples, 2), dtype=np.float64)
    beat = 60.0 / 112.0

    # Movement I & III: Warm G-Major 9 editorial progression
    chords_warm = [
        [55, 62, 66, 69, 71],  # Gmaj9
        [52, 59, 62, 66, 69],  # Em9
        [48, 55, 59, 62, 64],  # Cmaj9
        [50, 57, 60, 64, 67],  # D9sus4
    ]
    # Movement II: Atmospheric Em9 / Cmaj7#11 / Am9 / Bm7 Optical Theater progression
    chords_dark = [
        [52, 59, 62, 66, 71],  # Em9
        [48, 55, 59, 66, 71],  # Cmaj9#11
        [45, 52, 55, 59, 64],  # Am9
        [47, 54, 57, 62, 66],  # Bm9
    ]

    melody_warm = [74, 71, 69, 67, 71, 74, 76, 74]
    melody_dark = [71, 74, 78, 76, 71, 69, 74, 71]

    bar_idx = 0
    t_bar = 0.0
    while t_bar < total_dur - 1.1:
        in_dark = (t_dark_start <= t_bar < t_resolve_start)
        if in_dark:
            ch = chords_dark[bar_idx % len(chords_dark)]
            # Lush detuned optical glass pad across the bar
            for ni, midi in enumerate(ch):
                pan = -0.45 + 0.22 * ni
                add_stereo(bgm, t_bar + 0.02 * ni, optical_glass_pad(m2hz(midi), 4.0 * beat + 0.5), gain=0.055, pan=pan)
            # Deep minimalist sub kick on 1 and 3
            add_stereo(bgm, t_bar, soft_kick(0.18, deep=True), gain=0.22, pan=0.0)
            add_stereo(bgm, t_bar + 2.0 * beat, soft_kick(0.18, deep=True), gain=0.15, pan=0.0)
            # Crisp rim & celesta sparkle
            add_stereo(bgm, t_bar + 1.0 * beat, soft_rim(rng), gain=0.065, pan=-0.25)
            add_stereo(bgm, t_bar + 3.0 * beat, soft_rim(rng), gain=0.070, pan=0.25)
            add_stereo(bgm, t_bar + 0.5 * beat, glass_celesta(m2hz(melody_dark[bar_idx % len(melody_dark)] + 12), 1.3), gain=0.048, pan=0.35)
            add_stereo(bgm, t_bar + 2.5 * beat, glass_celesta(m2hz(melody_dark[(bar_idx + 3) % len(melody_dark)] + 12), 1.3), gain=0.042, pan=-0.35)
            # Sub bass root
            add_stereo(bgm, t_bar, soft_bass(m2hz(ch[0] - 12), 1.9 * beat), gain=0.14, pan=0.0)
        else:
            ch = chords_warm[bar_idx % len(chords_warm)]
            # Warm Rhodes chord with gentle human strum
            for ni, midi in enumerate(ch):
                pan = -0.36 + 0.18 * ni
                add_stereo(bgm, t_bar + 0.018 * ni, studio_rhodes(m2hz(midi), 3.9 * beat), gain=0.088, pan=pan)
            # Subtle bass pulse
            add_stereo(bgm, t_bar, soft_bass(m2hz(ch[0] - 12), 1.5 * beat), gain=0.15, pan=0.0)
            add_stereo(bgm, t_bar + 2.5 * beat, soft_bass(m2hz(ch[0] - 12), 1.2 * beat), gain=0.11, pan=0.0)
            # Light editorial pulse
            add_stereo(bgm, t_bar, soft_kick(0.16, deep=False), gain=0.20, pan=0.0)
            add_stereo(bgm, t_bar + 2.0 * beat, soft_kick(0.16, deep=False), gain=0.15, pan=0.0)
            for s in range(8):
                add_stereo(bgm, t_bar + s * 0.5 * beat, light_shaker(rng), gain=0.055 if s % 2 == 1 else 0.032, pan=0.24 if s % 2 else -0.24)
            # Delicate kalimba/pluck accent
            m_note = melody_warm[bar_idx % len(melody_warm)]
            add_stereo(bgm, t_bar + 1.5 * beat, warm_pluck(m2hz(m_note), 0.45), gain=0.052, pan=-0.28)
            add_stereo(bgm, t_bar + 3.5 * beat, warm_pluck(m2hz(m_note + 2), 0.45), gain=0.046, pan=0.28)
            if t_bar >= t_resolve_start:
                add_stereo(bgm, t_bar + 0.05, glass_celesta(m2hz(ch[-1] + 12), 1.5), gain=0.042, pan=0.22)

        t_bar += 4.0 * beat
        bar_idx += 1

    # Clean final warm Gmaj9 sustain chord on outro
    t_end_chord = max(0.0, total_dur - 1.9)
    for ni, midi in enumerate([55, 62, 66, 69, 71, 74]):
        add_stereo(bgm, t_end_chord + 0.025 * ni, studio_rhodes(m2hz(midi), 1.85), gain=0.075, pan=-0.35 + 0.14 * ni)

    # Fade in & out
    fade_in = np.minimum(1.0, np.arange(n_samples) / (0.65 * SR))
    fade_out = np.minimum(1.0, np.arange(n_samples)[::-1] / (1.5 * SR))
    bgm *= (fade_in * fade_out)[:, None]

    # --- 3. Word-Synced Tactile UI Micro-Foley (50+ Events!) ---
    sfx = np.zeros((n_samples, 2), dtype=np.float64)

    for idx, seg in enumerate(timeline):
        sid = seg["id"]
        ts = seg["start"]
        dur = seg["dur"]

        # Smooth transition foley between themes or chapters
        if idx > 0:
            prev_theme = timeline[idx - 1]["theme"]
            if seg["theme"] != prev_theme:
                add_stereo(sfx, ts - 0.16, foley_glass_curtain(rng, 0.48), gain=0.36, pan=0.0)
            elif seg["chapter"] != timeline[idx - 1]["chapter"]:
                add_stereo(sfx, ts - 0.10, foley_elastic_pop(1.05), gain=0.28, pan=0.0)
            else:
                add_stereo(sfx, ts - 0.06, foley_magnetic_click(rng, 1.0), gain=0.20, pan=0.0)

        # Scene-specific authentic UI foley
        if sid == "s01_hook":
            add_stereo(sfx, 0.15, foley_glass_curtain(rng, 0.45), gain=0.30, pan=0.0)
            add_stereo(sfx, ts + 2.4, foley_elastic_pop(0.95), gain=0.24, pan=0.15)
        elif sid == "s02_three_sins":
            add_stereo(sfx, ts + 2.5, foley_error_buzz(), gain=0.26, pan=-0.35)
            add_stereo(sfx, ts + 5.2, foley_error_buzz(), gain=0.26, pan=0.0)
            add_stereo(sfx, ts + 8.0, foley_error_buzz(), gain=0.26, pan=0.35)
        elif sid == "s03_root_cause":
            add_stereo(sfx, ts + 2.2, foley_elastic_pop(1.15), gain=0.28, pan=0.0)
            add_stereo(sfx, ts + 6.5, foley_chime_resolve(), gain=0.26, pan=0.0)
        elif sid == "s04_law1_spring":
            add_stereo(sfx, ts + 1.8, foley_elastic_pop(0.95), gain=0.25, pan=-0.2)
            add_stereo(sfx, ts + 5.6, foley_elastic_pop(1.18), gain=0.27, pan=0.2)
            add_stereo(sfx, ts + 8.4, foley_elastic_pop(1.08), gain=0.24, pan=0.0)
        elif sid == "s05_law2_opacity":
            add_stereo(sfx, ts + 2.2, foley_magnetic_click(rng, 0.9), gain=0.24, pan=-0.25)
            add_stereo(sfx, ts + 5.4, foley_elastic_pop(1.12), gain=0.26, pan=0.25)
            add_stereo(sfx, ts + 8.5, foley_magnetic_click(rng, 1.25), gain=0.22, pan=0.2)
        elif sid == "s06_law3_geometry":
            add_stereo(sfx, ts + 2.4, foley_magnetic_click(rng, 1.15), gain=0.24, pan=-0.15)
            add_stereo(sfx, ts + 5.2, foley_chime_resolve(), gain=0.22, pan=0.18)
        elif sid == "s07_flip_compare":
            add_stereo(sfx, ts + 1.8, foley_error_buzz(), gain=0.22, pan=-0.35)
            add_stereo(sfx, ts + 4.8, foley_elastic_pop(1.02), gain=0.30, pan=0.32)
            add_stereo(sfx, ts + 8.2, foley_elastic_pop(0.92), gain=0.26, pan=0.32)
        elif sid == "s08_chart_island":
            add_stereo(sfx, ts + 2.0, foley_elastic_pop(1.08), gain=0.28, pan=-0.30)
            add_stereo(sfx, ts + 5.5, foley_elastic_pop(1.18), gain=0.28, pan=0.30)
            add_stereo(sfx, ts + 8.6, foley_chime_resolve(), gain=0.24, pan=0.30)
        elif sid == "s09_morph_dock":
            add_stereo(sfx, ts + 1.8, foley_magnetic_click(rng, 1.15), gain=0.28, pan=-0.15)
            add_stereo(sfx, ts + 3.6, foley_chime_resolve(), gain=0.24, pan=0.10)
            for k in range(5):
                add_stereo(sfx, ts + 6.4 + k * 0.42, foley_magnetic_click(rng, 0.90 + k * 0.08), gain=0.18, pan=-0.4 + k * 0.2)
        elif sid == "s10_optics_lens":
            add_stereo(sfx, ts + 3.0, foley_glass_curtain(rng, 0.40), gain=0.24, pan=-0.2)
            add_stereo(sfx, ts + 7.2, foley_glass_curtain(rng, 0.42), gain=0.24, pan=0.2)
        elif sid == "s11_fluted_and_wire":
            add_stereo(sfx, ts + 1.6, foley_glass_curtain(rng, 0.36), gain=0.24, pan=-0.3)
            add_stereo(sfx, ts + 5.6, foley_elastic_pop(1.22), gain=0.26, pan=0.3)
        elif sid == "s12_hardware_led":
            add_stereo(sfx, ts + 1.8, foley_braun_toggle(rng), gain=0.36, pan=0.32)
            for k in range(4):
                add_stereo(sfx, ts + 4.4 + k * 0.65, foley_led_matrix_blip(1.0 + (k % 2) * 0.18), gain=0.20, pan=-0.32)
            add_stereo(sfx, ts + 8.4, foley_braun_toggle(rng), gain=0.34, pan=0.32)
        elif sid == "s13_voice_thinking":
            add_stereo(sfx, ts + 2.2, foley_elastic_pop(0.88), gain=0.24, pan=-0.28)
            add_stereo(sfx, ts + 6.2, foley_elastic_pop(1.20), gain=0.28, pan=0.28)
        elif sid == "s14_diff_swarm":
            add_stereo(sfx, ts + 1.6, foley_typing_burst(rng, count=10, step=0.06), gain=0.24, pan=-0.28)
            add_stereo(sfx, ts + 4.5, foley_chime_resolve(), gain=0.24, pan=-0.25)
            add_stereo(sfx, ts + 6.2, foley_led_matrix_blip(1.12), gain=0.22, pan=0.28)
            add_stereo(sfx, ts + 7.8, foley_led_matrix_blip(1.30), gain=0.22, pan=0.32)
        elif sid == "s15_wall_6x6":
            add_stereo(sfx, ts + 0.9, foley_elastic_pop(1.05), gain=0.26, pan=0.0)
            add_stereo(sfx, ts + 4.2, foley_magnetic_click(rng, 1.15), gain=0.22, pan=0.2)
        elif sid == "s16_odometer_install":
            add_stereo(sfx, ts + 0.5, foley_odometer_roll(rng, ticks=8), gain=0.30, pan=0.0)
            add_stereo(sfx, ts + 3.2, foley_typing_burst(rng, count=18, step=0.058), gain=0.28, pan=-0.10)
            add_stereo(sfx, ts + 5.6, foley_chime_resolve(), gain=0.30, pan=0.0)
        elif sid == "s17_cheatsheet":
            add_stereo(sfx, ts + 1.8, foley_camera_shutter(rng), gain=0.36, pan=0.0)
            add_stereo(sfx, ts + 4.5, foley_magnetic_click(rng, 1.10), gain=0.20, pan=0.0)
        elif sid == "s18_outro":
            add_stereo(sfx, ts + 0.8, foley_chime_resolve(), gain=0.30, pan=0.0)

    # --- 4. Mix & Master to Broadcast -17.0 dB RMS ---
    master = vo_buf + bgm * duck_gain[:, None] + sfx
    rms = np.sqrt(np.mean(master ** 2))
    target_rms = 10.0 ** (-17.0 / 20.0)
    if rms > 1e-9:
        master = np.tanh(master * (target_rms / rms) * 0.96) / 0.96

    bgm_only = bgm * 1.12 + sfx * 0.92
    rms_b = np.sqrt(np.mean(bgm_only ** 2))
    if rms_b > 1e-9:
        bgm_only = np.tanh(bgm_only * (10.0 ** (-19.0 / 20.0) / rms_b) * 0.95) / 0.95

    write_wav(os.path.join(BASE, "flagship_master.wav"), master)
    write_wav(os.path.join(BASE, "flagship_bgm_only.wav"), bgm_only)

    tl_out = {
        "title": ep["title"],
        "total_dur": total_dur,
        "fps": 60,
        "total_frames": int(round(total_dur * 60)),
        "chapters": [
            {"idx": 0, "num": "01", "label": "痛点拆解", "en": "Why AI UI Fails"},
            {"idx": 1, "num": "02", "label": "物理铁律", "en": "3 Physical Laws"},
            {"idx": 2, "num": "03", "label": "空间状态", "en": "Spatial & State"},
            {"idx": 3, "num": "04", "label": "光学硬件", "en": "Optics & Hardware"},
            {"idx": 4, "num": "05", "label": "智能体UI", "en": "AI Agent Native"},
            {"idx": 5, "num": "06", "label": "安装速查", "en": "Install & Sheet"},
        ],
        "segments": timeline,
    }
    with open(os.path.join(BASE, "timeline.json"), "w", encoding="utf-8") as f:
        json.dump(tl_out, f, ensure_ascii=False, indent=2)

    print(f"Mastered flagship_master.wav ({total_dur:.2f}s) | RMS={20*np.log10(np.sqrt(np.mean(master**2))):.1f} dB | Peak={20*np.log10(np.max(np.abs(master))):.1f} dB")


if __name__ == "__main__":
    main()
