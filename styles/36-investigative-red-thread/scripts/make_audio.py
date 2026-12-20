#!/usr/bin/env python3
"""
Investigative Dossier & Red-Thread Corkboard — 92 BPM D-Minor Thriller Score & Foley Engine.
Completely distinct from jazz/pop: bowed cello drone, pizzicato double-bass pulse, wristwatch ticks,
dark felt piano, typewriter clacks, pushpin thwacks, red yarn zip-snaps, yellow marker swipes,
and a cinematic sub-bass boom on the Lehman collapse!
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


def cello_drone(hz, dur):
    t = np.arange(int(dur * SR), dtype=np.float64) / SR
    vib = 1.0 + 0.0028 * np.sin(2.0 * np.pi * 4.8 * t)
    ph = 2.0 * np.pi * np.cumsum(hz * vib) / SR
    sig = (
        np.sin(ph) * 0.56
        + np.sin(ph * 2.0) * 0.24
        + np.sin(ph * 3.0) * 0.12
        + np.sin(ph * 4.0) * 0.05
    )
    env = np.minimum(1.0, t / 0.35) * np.minimum(1.0, np.maximum(0.0, (dur - t) / 0.45))
    return np.tanh(sig * 1.15) * env


def pizz_bass(hz, dur=0.50):
    t = np.arange(int(dur * SR), dtype=np.float64) / SR
    sig = (
        np.sin(2.0 * np.pi * hz * t) * 0.80
        + np.sin(2.0 * np.pi * hz * 2.0 * t) * 0.26 * np.exp(-t * 8.0)
        + np.sin(2.0 * np.pi * hz * 3.0 * t) * 0.10 * np.exp(-t * 18.0)
    )
    return np.tanh(sig * 1.2) * np.minimum(1.0, t / 0.004) * np.exp(-t * 6.5)


def dark_felt_piano(hz, dur=2.2):
    t = np.arange(int(dur * SR), dtype=np.float64) / SR
    sig = (
        np.sin(2.0 * np.pi * hz * t) * 0.78
        + np.sin(2.0 * np.pi * hz * 2.0 * t) * 0.15 * np.exp(-t * 3.5)
        + np.sin(2.0 * np.pi * hz * 3.0 * t) * 0.04 * np.exp(-t * 10.0)
    )
    env = np.minimum(1.0, t / 0.015) * np.exp(-t * 1.15)
    fade = np.minimum(1.0, np.maximum(0.0, (dur - t) / 0.10))
    return sig * env * fade


def watch_tick(rng, high=True):
    dur = 0.025
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float64) / SR
    f = 3400.0 if high else 2600.0
    s = np.sin(2.0 * np.pi * f * t) * np.exp(-t * 170.0) * 0.6 + rng.standard_normal(n) * np.exp(-t * 280.0) * 0.25
    return s * np.minimum(1.0, t / 0.0008)


def low_pulse_kick(dur=0.22):
    t = np.arange(int(dur * SR), dtype=np.float64) / SR
    freq = 36.0 + 78.0 * np.exp(-t * 32.0)
    ph = 2.0 * np.pi * np.cumsum(freq) / SR
    return np.tanh(np.sin(ph) * 1.25) * np.minimum(1.0, t / 0.004) * np.exp(-t * 12.0)


# --- Investigative War-Room Tactile Foley ---

def foley_pushpin(rng):
    """Crisp metallic tack + cork thwack."""
    dur = 0.09
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float64) / SR
    thwack = np.sin(2.0 * np.pi * (190.0 - 95.0 * t) * t) * np.exp(-t * 48.0) * 0.78
    pin = np.sin(2.0 * np.pi * 2450.0 * t) * np.exp(-t * 120.0) * 0.28
    cork = rng.standard_normal(n) * np.exp(-t * 95.0) * 0.30
    return np.tanh((thwack + pin + cork) * 1.2) * np.minimum(1.0, t / 0.001)


def foley_yarn_zip(rng, dur=0.38):
    """Taut red thread zipping across corkboard & snapping tight."""
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float64) / SR
    u = t / dur
    noise = rng.standard_normal(n)
    bp = (np.convolve(noise, np.ones(6) / 6, mode="same") - np.convolve(noise, np.ones(24) / 24, mode="same")) * 2.2
    zip_env = np.sin(np.pi * u) ** 1.4
    # Taut snap near end
    snap_t = np.maximum(0.0, t - dur * 0.82)
    snap = np.sin(2.0 * np.pi * 220.0 * snap_t) * np.exp(-snap_t * 55.0) * (t >= dur * 0.82) * 0.70
    return bp * zip_env * 0.55 + snap


def foley_highlighter(rng, dur=0.34):
    """Felt-tip yellow highlighter marker sweeping across paper."""
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float64) / SR
    u = t / dur
    noise = rng.standard_normal(n)
    hp = np.convolve(noise, np.ones(5) / 5, mode="same") - np.convolve(noise, np.ones(19) / 19, mode="same")
    return hp * 2.0 * (np.sin(np.pi * u) ** 0.9) * 0.48


def foley_typewriter_burst(rng, count=5):
    dur = count * 0.075 + 0.06
    out = np.zeros(int(dur * SR), dtype=np.float64)
    for i in range(count):
        i0 = int(i * 0.072 * SR)
        klen = int(0.045 * SR)
        t = np.arange(klen, dtype=np.float64) / SR
        clack = (
            np.sin(2.0 * np.pi * (1450.0 + (i % 3) * 180.0) * t) * np.exp(-t * 140.0) * 0.45
            + rng.standard_normal(klen) * np.exp(-t * 190.0) * 0.40
        )
        out[i0:i0 + klen] += clack
    return out


def foley_stamp(rng):
    dur = 0.24
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float64) / SR
    thud = np.sin(2.0 * np.pi * (96.0 - 52.0 * t) * t) * np.exp(-t * 21.0) * 0.88
    slap = rng.standard_normal(n) * np.exp(-t * 80.0) * 0.30
    return np.tanh((thud + slap) * 1.25) * np.minimum(1.0, t / 0.0015)


def foley_sub_boom(dur=1.8):
    t = np.arange(int(dur * SR), dtype=np.float64) / SR
    freq = 68.0 * np.exp(-t * 2.6) + 28.0
    ph = 2.0 * np.pi * np.cumsum(freq) / SR
    return np.tanh(np.sin(ph) * 1.35) * np.minimum(1.0, t / 0.008) * np.exp(-t * 1.85)


def reverb(buf, wet=0.20):
    out = buf.copy()
    for d_s, g, c in [(0.028, 0.38, -0.32), (0.064, 0.26, 0.34), (0.112, 0.16, -0.24)]:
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
    ep = json.load(open(os.path.join(BASE, "episode.json"), encoding="utf-8"))
    cursor = 0.40
    scenes_meta = []
    all_words = []
    vo_clips = []

    for idx, seg in enumerate(ep["segments"]):
        sid = seg["id"]
        wmeta = json.load(open(os.path.join(AUDIO_DIR, f"vo_{sid}_words.json"), encoding="utf-8"))
        wav_arr = decode_mp3(os.path.join(AUDIO_DIR, f"vo_{sid}.mp3"))
        speech_end = max(w["offset_s"] + w["duration_s"] for w in wmeta["words"])

        # Smooth 0.55s camera red-yarn flight glide between evidence stations!
        flight_dur = 0.55 if idx > 0 else 0.0
        scene_start = cursor
        vo_start = round(scene_start + flight_dur, 3)
        tail_pad = 0.38 if idx < len(ep["segments"]) - 1 else 2.60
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

    for sc in scenes_meta:
        print(f"=== ACT {sc['id']} ({sc['start']:.2f}-{sc['end']:.2f}s, vo={sc['vo_start']:.2f}s) ===")
        print(" ".join(f"{i}:{w['text']}@{w['t0']:.2f}" for i, w in enumerate(sc["words"])))

    # --- Build Dark D-Minor Investigative Thriller Score (92 BPM) ---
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
    win = int(0.20 * SR)
    vo_env = np.convolve(vo_mono, np.ones(win) / win, mode="same")
    duck_mask = np.clip(vo_env * 14.0, 0.0, 1.0)
    bgm_duck = 1.0 - 0.65 * duck_mask

    rng = np.random.default_rng(20080915)
    beat = 60.0 / 92.0  # 0.652s
    bar = beat * 4.0
    n_bars = int(np.ceil(total_dur / bar))
    # D minor thriller harmonic cycle: Dm -> Bbmaj7 -> Gm7 -> A7sus4
    roots = [38, 34, 43, 45]
    piano_chords = [
        [62, 65, 69],  # Dm
        [58, 62, 65],  # Bb
        [55, 58, 62],  # Gm
        [57, 62, 64],  # Asus4
    ]
    ostinato = [0, 7, 3, 7, 0, 7, 10, 7]
    crash_t = scenes_meta[5]["start"]
    epilogue_t = scenes_meta[6]["vo_start"] + 10.2

    for b in range(n_bars):
        tb = b * bar
        if tb >= total_dur - 0.15:
            break
        rt = roots[b % 4]
        ch = piano_chords[b % 4]
        is_epi = tb >= epilogue_t
        is_high_tension = (scenes_meta[4]["start"] <= tb < scenes_meta[6]["start"])

        # Deep atmospheric cello drone (whole bar)
        add_stereo(bgm_buf, tb, cello_drone(m2hz(rt), min(bar * 1.04, total_dur - tb)), 0.25 if not is_epi else 0.28, -0.15)
        add_stereo(bgm_buf, tb, cello_drone(m2hz(rt + 7), min(bar * 1.04, total_dur - tb)), 0.11, 0.22)

        # Moody dark felt-piano downbeat chord
        for j, m in enumerate(ch):
            add_stereo(bgm_buf, tb + j * 0.035, dark_felt_piano(m2hz(m), bar * 0.95), 0.14 if is_epi else 0.11, -0.25 + 0.25 * j)

        if not is_epi:
            # 8th-note pizzicato tension ostinato + wristwatch ticks
            for e in range(8):
                te = tb + e * (beat * 0.5)
                if te >= total_dur - 0.2:
                    break
                add_stereo(bgm_buf, te, watch_tick(rng, high=(e % 2 == 0)), 0.13 if is_high_tension else 0.09, 0.30 if e % 2 == 0 else -0.30)
                if e in (0, 2, 4, 6) or is_high_tension:
                    add_stereo(bgm_buf, te, pizz_bass(m2hz(rt + 12 + ostinato[e]), 0.38), 0.18, -0.12 if e % 2 == 0 else 0.12)
            # Heartbeat sub-pulse on beats 1 & 3
            add_stereo(bgm_buf, tb, low_pulse_kick(0.22), 0.34 if is_high_tension else 0.24, 0.0)
            add_stereo(bgm_buf, tb + beat * 2.0, low_pulse_kick(0.22), 0.24 if is_high_tension else 0.16, 0.0)
        else:
            # Final haunting D-minor resolution note
            if b == n_bars - 1:
                add_stereo(bgm_buf, tb + 0.1, dark_felt_piano(m2hz(74), 2.8), 0.16, 0.0)

    bgm_buf = reverb(bgm_buf, 0.22)

    # --- Exact Word-Aligned Detective Foley ---
    def find_word(sid, sub):
        for w in all_words:
            if w["scene"] == sid and sub in w["text"]:
                return w["t0"]
        return None

    # Opening typewriter burst + pushpin
    add_stereo(foley_buf, 0.15, foley_typewriter_burst(rng, 6), 0.32, 0.0)
    add_stereo(foley_buf, 0.35, foley_pushpin(rng), 0.40, 0.0)

    # Red yarn zip + pushpin thwack on every station flight!
    for sc in scenes_meta[1:]:
        add_stereo(foley_buf, sc["start"] + 0.05, foley_yarn_zip(rng, 0.42), 0.42, 0.0)
        add_stereo(foley_buf, sc["start"] + 0.44, foley_pushpin(rng), 0.42, 0.10)

    cues = [
        ("01", "七百", foley_highlighter(rng, 0.38), 0.40, 0.0),
        ("02", "零首付", foley_highlighter(rng, 0.38), 0.42, -0.15),
        ("02", "飙升", foley_stamp(rng), 0.38, 0.12),
        ("03", "三A", foley_stamp(rng), 0.46, 0.0),
        ("04", "定制", foley_typewriter_burst(rng, 5), 0.30, 0.0),
        ("04", "笑出", foley_stamp(rng), 0.44, 0.10),
        ("05", "保费", foley_highlighter(rng, 0.35), 0.38, 0.0),
        ("05", "冻结", foley_stamp(rng), 0.48, 0.0),
        ("06", "倒塌", foley_sub_boom(1.8), 0.56, 0.0),
        ("06", "破产", foley_stamp(rng), 0.48, -0.10),
        ("06", "十万亿", foley_sub_boom(1.6), 0.48, 0.0),
        ("07", "一亿", foley_pushpin(rng), 0.38, -0.15),
        ("07", "四百八十九", foley_stamp(rng), 0.44, 0.0),
        ("07", "真相", foley_highlighter(rng, 0.48), 0.42, 0.0),
    ]
    for sid, sub, sig, g, pan in cues:
        tw = find_word(sid, sub)
        if tw is not None:
            add_stereo(foley_buf, tw, sig, g, pan)

    foley_buf = reverb(foley_buf, 0.14)

    bgm_rms = float(np.sqrt(np.mean(bgm_buf ** 2) + 1e-12))
    bgm_norm = bgm_buf * (10.0 ** (-18.8 / 20.0) / bgm_rms)

    master = vo_buf * 1.12 + bgm_norm * bgm_duck[:, None] + foley_buf * 0.54
    bgm_only = bgm_norm * 1.25 + foley_buf * 0.48

    def finalize(buf, target_db=-17.0):
        fi, fo = int(0.02 * SR), int(1.4 * SR)
        buf[:fi] *= np.linspace(0.0, 1.0, fi)[:, None]
        buf[-fo:] *= np.linspace(1.0, 0.0, fo)[:, None]
        r = float(np.sqrt(np.mean(buf ** 2) + 1e-12))
        buf *= (10.0 ** (target_db / 20.0)) / r
        return 0.89 * np.tanh(buf / 0.89)

    master = finalize(master, -17.0)
    bgm_only = finalize(bgm_only, -17.2)

    p_m = os.path.join(BASE, "dossier_master.wav")
    p_b = os.path.join(BASE, "dossier_bgm_only.wav")
    save_wav(p_m, master)
    save_wav(p_b, bgm_only)
    for lbl, p, a in [("Master", p_m, master), ("BGM-Only", p_b, bgm_only)]:
        rms = 20.0 * np.log10(float(np.sqrt(np.mean(a ** 2) + 1e-12)))
        pk = 20.0 * np.log10(float(np.max(np.abs(a)) + 1e-12))
        print(f"{lbl:8s}: {p} | RMS={rms:.2f} dB | Peak={pk:.2f} dBFS")


if __name__ == "__main__":
    main()
