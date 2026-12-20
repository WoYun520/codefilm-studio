#!/usr/bin/env python3
"""
Tokyo 2-Tone Risograph Zine — 116 BPM Shibuya Analog Synth & Printshop Foley Mixer.
Reuses verified Edge-TTS Mandarin narration from ai_brake_maquette/audio/ while creating
a completely fresh, energetic Tokyo indie-zine sonic identity:
- Warm detuned Juno-106 analog synth chords + crisp 116 BPM punchy dry groove + funky synth bass
- Tactile Riso MZ1090 dual-drum paper-feed whirrs, ink-roller clacks, mechanical stamps & brake snaps
- Automatic -8.5 dB sidechain ducking under speech
"""
import json
import os
import subprocess
import wave
import numpy as np

SR = 48000
BASE = os.path.dirname(os.path.abspath(__file__))
VO_SRC = os.path.expanduser("~/Downloads/视频/ai_brake_maquette")
AUDIO_DIR = os.path.join(VO_SRC, "audio")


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


def juno_pad(hz, dur=1.9):
    """Warm detuned vintage Tokyo Juno-106 polysynth chord voice."""
    t = np.arange(int(dur * SR), dtype=np.float64) / SR
    # Softened sawtooth-ish harmonic stack with lush chorus detune
    s1 = np.sin(2.0 * np.pi * hz * 0.9985 * t) * 0.55 + np.sin(2.0 * np.pi * hz * 2.0 * 0.9985 * t) * 0.24 + np.sin(2.0 * np.pi * hz * 3.0 * t) * 0.10
    s2 = np.sin(2.0 * np.pi * hz * 1.0015 * t) * 0.55 + np.sin(2.0 * np.pi * hz * 2.0 * 1.0015 * t) * 0.24
    sig = (s1 + s2) * 0.5
    env = np.minimum(1.0, t / 0.025) * np.exp(-t * 0.85)
    fade = np.minimum(1.0, np.maximum(0.0, (dur - t) / 0.09))
    return np.tanh(sig * 1.1) * env * fade


def synth_bass(hz, dur=0.42):
    t = np.arange(int(dur * SR), dtype=np.float64) / SR
    sig = (
        np.sin(2.0 * np.pi * hz * t) * 0.72
        + np.sin(2.0 * np.pi * hz * 2.0 * t) * 0.34 * np.exp(-t * 7.5)
        + np.sin(2.0 * np.pi * hz * 3.0 * t) * 0.14 * np.exp(-t * 14.0)
    )
    return np.tanh(sig * 1.35) * np.minimum(1.0, t / 0.005) * np.exp(-t * 4.2)


def punchy_kick(dur=0.17):
    t = np.arange(int(dur * SR), dtype=np.float64) / SR
    freq = 48.0 + 115.0 * np.exp(-t * 44.0)
    ph = 2.0 * np.pi * np.cumsum(freq) / SR
    return np.tanh(np.sin(ph) * 1.3) * np.minimum(1.0, t / 0.002) * np.exp(-t * 17.0)


def dry_snare(rng, dur=0.13):
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float64) / SR
    body = np.sin(2.0 * np.pi * (195.0 - 55.0 * t) * t) * np.exp(-t * 28.0) * 0.55
    snap = rng.standard_normal(n) * np.exp(-t * 36.0) * 0.45
    return np.tanh((body + snap) * 1.15) * np.minimum(1.0, t / 0.001)


def crisp_hat(rng, dur=0.055, open_h=False):
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float64) / SR
    noise = rng.standard_normal(n)
    hp = np.concatenate([[0.0, 0.0], np.diff(noise, n=2)]) * 0.45
    return hp * np.exp(-t * (16.0 if open_h else 65.0)) * np.minimum(1.0, t / 0.0015)


def bell_arp(hz, dur=0.35):
    t = np.arange(int(dur * SR), dtype=np.float64) / SR
    return (np.sin(2.0 * np.pi * hz * t) * 0.7 + np.sin(2.0 * np.pi * hz * 2.0 * t) * 0.25 * np.exp(-t * 12.0)) * np.minimum(1.0, t / 0.002) * np.exp(-t * 8.0)


# --- Tactile Risograph Printshop Foley ---

def foley_riso_feed(rng, dur=0.28):
    """Riso MZ1090 dual-drum roller paper-feed zip + mechanical clack."""
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float64) / SR
    u = t / dur
    noise = rng.standard_normal(n)
    bp = (np.convolve(noise, np.ones(6) / 6, mode="same") - np.convolve(noise, np.ones(26) / 26, mode="same")) * 2.5
    roller = np.sin(2.0 * np.pi * (320.0 + 180.0 * u) * t) * 0.22 * np.sin(np.pi * u)
    clack_t = np.maximum(0.0, t - dur * 0.72)
    clack = np.sin(2.0 * np.pi * 890.0 * clack_t) * np.exp(-clack_t * 95.0) * (t >= dur * 0.72) * 0.55
    return bp * (np.sin(np.pi * u) ** 1.1) * 0.55 + roller + clack


def foley_brake_slam(rng):
    """Heavy industrial lever brake metallic thud + mechanical ratchet lock."""
    dur = 0.28
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float64) / SR
    thud = np.sin(2.0 * np.pi * (115.0 - 65.0 * t) * t) * np.exp(-t * 20.0) * 0.85
    metal = np.sin(2.0 * np.pi * 1120.0 * t) * np.exp(-t * 32.0) * 0.30
    snap = rng.standard_normal(n) * np.exp(-t * 90.0) * 0.35
    return np.tanh((thud + metal + snap) * 1.25) * np.minimum(1.0, t / 0.001)


def foley_shutter(rng):
    dur = 0.085
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float64) / SR
    s = np.sin(2.0 * np.pi * 1680.0 * t) * np.exp(-t * 110.0) * 0.55 + rng.standard_normal(n) * np.exp(-t * 140.0) * 0.35
    return s * np.minimum(1.0, t / 0.0008)


def reverb(buf, wet=0.16):
    out = buf.copy()
    for d_s, g, c in [(0.022, 0.35, -0.3), (0.048, 0.24, 0.32), (0.088, 0.14, -0.22)]:
        d = int(d_s * SR)
        if d < len(buf):
            dl = np.zeros_like(buf)
            dl[d:, 0] = buf[:-d, 0] * (1.0 - max(0.0, c)) + buf[:-d, 1] * max(0.0, c)
            dl[d:, 1] = buf[:-d, 1] * (1.0 + min(0.0, c)) + buf[:-d, 0] * abs(min(0.0, c))
            out += dl * (g * wet)
    return out


def save_wav(path, buf):
    pcm = np.clip(buf * 32767.0, -32768, 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


def main():
    ep = json.load(open(os.path.join(VO_SRC, "episode.json"), encoding="utf-8"))
    cursor = 0.28
    scenes_meta = []
    all_words = []
    vo_clips = []

    for idx, seg in enumerate(ep["segments"]):
        sid = seg["id"]
        wmeta = json.load(open(os.path.join(AUDIO_DIR, f"vo_{sid}_words.json"), encoding="utf-8"))
        wav_arr = decode_mp3(os.path.join(AUDIO_DIR, f"vo_{sid}.mp3"))
        speech_end = max(w["offset_s"] + w["duration_s"] for w in wmeta["words"])

        # Crisp 0.36s Cobalt/Orange negative-invert Riso flash card before Acts 02..05
        flash_dur = 0.36 if 1 <= idx <= 4 else 0.0
        scene_start = cursor
        vo_start = round(scene_start + flash_dur + (0.08 if idx > 0 else 0.0), 3)
        tail_pad = 0.32 if idx < len(ep["segments"]) - 1 else 2.50
        scene_end = round(vo_start + speech_end + tail_pad, 3)

        rms = float(np.sqrt(np.mean(wav_arr ** 2) + 1e-12))
        wav_arr = wav_arr * (10.0 ** (-17.2 / 20.0) / rms)
        vo_clips.append((vo_start, wav_arr))

        seg_words = []
        for w in wmeta["words"]:
            gt0 = round(vo_start + w["offset_s"], 3)
            gt1 = round(gt0 + w["duration_s"], 3)
            tok = {"text": w["text"], "t0": gt0, "t1": gt1, "scene": sid}
            seg_words.append(tok)
            all_words.append(tok)

        scenes_meta.append({
            "id": sid,
            "scene": seg["scene"],
            "start": round(scene_start, 3),
            "vo_start": vo_start,
            "flash_end": round(scene_start + flash_dur, 3),
            "end": scene_end,
            "vo_text": seg["vo_text"],
            "words": seg_words,
        })
        cursor = scene_end

    total_dur = round(np.ceil(cursor * 2.0) / 2.0, 2)
    total_frames = int(round(total_dur * 60))
    scenes_meta[-1]["end"] = total_dur

    timeline = {
        "fps": 60,
        "duration": total_dur,
        "total_frames": total_frames,
        "scenes": scenes_meta,
        "words": all_words,
    }
    tl_path = os.path.join(BASE, "timeline.json")
    with open(tl_path, "w", encoding="utf-8") as f:
        json.dump(timeline, f, ensure_ascii=False, indent=2)
    print(f"Saved timeline: {tl_path} ({total_dur:.2f}s / {total_frames} frames)")

    # --- 116 BPM Tokyo Shibuya Electronic Indie-Zine Groove (E Minor / G Major) ---
    N = int(round(total_dur * SR))
    vo_buf = np.zeros((N, 2), dtype=np.float64)
    bgm_buf = np.zeros((N, 2), dtype=np.float64)
    foley_buf = np.zeros((N, 2), dtype=np.float64)

    for vstart, arr in vo_clips:
        i0 = int(round(vstart * SR))
        k = min(len(arr), N - i0)
        if k > 0:
            vo_buf[i0:i0 + k] += arr[:k]

    vo_mono = np.abs(vo_buf.mean(axis=1))
    win = int(0.18 * SR)
    vo_env = np.convolve(vo_mono, np.ones(win) / win, mode="same")
    duck_mask = np.clip(vo_env * 14.0, 0.0, 1.0)
    bgm_duck = 1.0 - 0.64 * duck_mask

    rng = np.random.default_rng(109026)
    beat = 60.0 / 116.0  # 0.5172s
    bar = beat * 4.0
    n_bars = int(np.ceil(total_dur / bar))
    # Cool Shibuya city-pop / indie-electronic chord cycle: Em9 -> Cmaj9 -> Am9 -> B7#5
    chords = [
        [52, 55, 59, 62, 66],  # Em9
        [48, 52, 55, 59, 62],  # Cmaj9
        [45, 48, 52, 55, 59],  # Am9
        [47, 51, 55, 57, 62],  # B7alt
    ]
    bass_roots = [40, 36, 45, 47]
    epilogue_t = scenes_meta[-1]["start"]

    for b in range(n_bars):
        tb = b * bar
        if tb >= total_dur - 0.1:
            break
        is_epi = tb >= epilogue_t
        ch = chords[0] if b >= n_bars - 2 else chords[b % 4]
        rt = bass_roots[0] if b >= n_bars - 2 else bass_roots[b % 4]

        for j, m in enumerate(ch[:4]):
            add_stereo(bgm_buf, tb + j * 0.018, juno_pad(m2hz(m), min(bar * 0.96, total_dur - tb)), 0.13 if not is_epi else 0.17, -0.28 + 0.18 * j)

        if not is_epi:
            # Punchy Tokyo indie-electronic beat + syncopated synth bass
            for q in range(4):
                tq = tb + q * beat
                if q in (0, 2):
                    add_stereo(bgm_buf, tq, punchy_kick(0.17), 0.34, 0.0)
                if q == 2:
                    add_stereo(bgm_buf, tq + beat * 0.5, punchy_kick(0.15), 0.22, 0.0)
                if q in (1, 3):
                    add_stereo(bgm_buf, tq, dry_snare(rng, 0.13), 0.25, -0.10)
                add_stereo(bgm_buf, tq, crisp_hat(rng, 0.055), 0.15, 0.24)
                add_stereo(bgm_buf, tq + beat * 0.5, crisp_hat(rng, 0.065, open_h=(q == 3)), 0.12, 0.24)
            # Syncopated synth bass groove
            for step, off, semi in [(0, 0.0, 0), (1, 0.75, 0), (2, 1.5, 7), (3, 2.5, 5), (4, 3.25, 3)]:
                add_stereo(bgm_buf, tb + off * beat, synth_bass(m2hz(rt + semi), 0.35), 0.25, -0.05)
            # Bright Tokyo FM bell accents
            add_stereo(bgm_buf, tb + beat * 0.5, bell_arp(m2hz(ch[4] + 12), 0.35), 0.12, 0.30)
            add_stereo(bgm_buf, tb + beat * 2.25, bell_arp(m2hz(ch[3] + 12), 0.35), 0.11, -0.28)
        else:
            add_stereo(bgm_buf, tb, synth_bass(m2hz(rt), min(bar, total_dur - tb)), 0.20, 0.0)
            if b == n_bars - 1:
                for j, m in enumerate([64, 67, 71, 74]):
                    add_stereo(bgm_buf, tb + j * 0.07, bell_arp(m2hz(m), 1.5), 0.14, -0.24 + 0.16 * j)

    bgm_buf = reverb(bgm_buf, 0.16)

    # --- Word-Synced Risograph Printshop Foley ---
    def find_word(sid, sub):
        for w in all_words:
            if w["scene"] == sid and sub in w["text"]:
                return w["t0"]
        return None

    add_stereo(foley_buf, 0.10, foley_riso_feed(rng, 0.28), 0.40, 0.0)
    for sc in scenes_meta[1:]:
        add_stereo(foley_buf, sc["start"], foley_riso_feed(rng, 0.30), 0.44, 0.0)
        if sc["flash_end"] > sc["start"]:
            add_stereo(foley_buf, sc["start"] + 0.03, foley_shutter(rng), 0.36, 0.12)

    cues = [
        ("01", "刹车", foley_brake_slam(rng), 0.48, 0.0),
        ("02", "六周", foley_brake_slam(rng), 0.46, -0.10),
        ("02", "一百", foley_riso_feed(rng, 0.25), 0.38, 0.15),
        ("03", "十四天", foley_brake_slam(rng), 0.48, 0.0),
        ("03", "切断", foley_shutter(rng), 0.42, -0.12),
        ("04", "困惑度", foley_shutter(rng), 0.40, 0.10),
        ("04", "控制权", foley_brake_slam(rng), 0.44, 0.0),
        ("05", "囚徒", foley_riso_feed(rng, 0.26), 0.40, -0.15),
        ("05", "统一", foley_brake_slam(rng), 0.48, 0.0),
        ("06", "刹车", foley_brake_slam(rng), 0.46, 0.0),
    ]
    for sid, sub, sig, g, pan in cues:
        tw = find_word(sid, sub)
        if tw is not None:
            add_stereo(foley_buf, tw, sig, g, pan)

    foley_buf = reverb(foley_buf, 0.13)

    bgm_rms = float(np.sqrt(np.mean(bgm_buf ** 2) + 1e-12))
    bgm_norm = bgm_buf * (10.0 ** (-19.0 / 20.0) / bgm_rms)

    master = vo_buf * 1.12 + bgm_norm * bgm_duck[:, None] + foley_buf * 0.54
    bgm_only = bgm_norm * 1.25 + foley_buf * 0.48

    def finalize(buf, target_db=-17.0):
        fi, fo = int(0.015 * SR), int(1.2 * SR)
        buf[:fi] *= np.linspace(0.0, 1.0, fi)[:, None]
        buf[-fo:] *= np.linspace(1.0, 0.0, fo)[:, None]
        r = float(np.sqrt(np.mean(buf ** 2) + 1e-12))
        buf *= (10.0 ** (target_db / 20.0)) / r
        return 0.89 * np.tanh(buf / 0.89)

    master = finalize(master, -17.0)
    bgm_only = finalize(bgm_only, -17.2)

    p_m = os.path.join(BASE, "riso_master.wav")
    p_b = os.path.join(BASE, "riso_bgm_only.wav")
    save_wav(p_m, master)
    save_wav(p_b, bgm_only)
    for lbl, p, a in [("Master", p_m, master), ("BGM-Only", p_b, bgm_only)]:
        rms = 20.0 * np.log10(float(np.sqrt(np.mean(a ** 2) + 1e-12)))
        pk = 20.0 * np.log10(float(np.max(np.abs(a)) + 1e-12))
        print(f"{lbl:8s}: {p} | RMS={rms:.2f} dB | Peak={pk:.2f} dBFS")


if __name__ == "__main__":
    main()
