#!/usr/bin/env python3
"""
Warren Buffett Director's Cut 2.0 (10-Act, 11-Sticker, 4:5 X-Native) Audio & Timeline Builder.
"""
import json
import os
import subprocess
import wave
import numpy as np

SR = 48000
BASE = os.path.dirname(os.path.abspath(__file__))
AUDIO_DIR = os.path.join(BASE, "audio")


def decode_mp3_to_float(mp3_path: str) -> np.ndarray:
    cmd = [
        "ffmpeg", "-v", "error", "-i", mp3_path,
        "-ar", str(SR), "-ac", "2", "-f", "s16le", "-c:a", "pcm_s16le", "-",
    ]
    raw = subprocess.check_output(cmd)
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


def rhodes(hz, dur=1.6):
    t = np.arange(int(dur * SR), dtype=np.float64) / SR
    sig = (
        np.sin(2.0 * np.pi * hz * t) * 0.70
        + np.sin(2.0 * np.pi * hz * 2.0 * t) * 0.22 * np.exp(-t * 3.0)
        + np.sin(2.0 * np.pi * hz * 3.0 * t) * 0.10 * np.exp(-t * 9.0)
    )
    env = np.minimum(1.0, t / 0.008) * np.exp(-t * 1.25)
    fade = np.minimum(1.0, np.maximum(0.0, (dur - t) / 0.06))
    return sig * env * fade


def upright_bass(hz, dur=0.52):
    t = np.arange(int(dur * SR), dtype=np.float64) / SR
    sig = np.sin(2.0 * np.pi * hz * t) * 0.84 + np.sin(2.0 * np.pi * hz * 2.0 * t) * 0.20 * np.exp(-t * 5.0)
    env = np.minimum(1.0, t / 0.009) * np.exp(-t * 3.0)
    fade = np.minimum(1.0, np.maximum(0.0, (dur - t) / 0.04))
    return np.tanh(sig * 1.15) * env * fade


def marimba(hz, dur=0.45):
    t = np.arange(int(dur * SR), dtype=np.float64) / SR
    return (
        np.sin(2.0 * np.pi * hz * t) * np.exp(-t * 8.5)
        + np.sin(2.0 * np.pi * hz * 3.98 * t) * np.exp(-t * 28.0) * 0.24
    ) * np.minimum(1.0, t / 0.002)


def soft_kick(dur=0.18):
    t = np.arange(int(dur * SR), dtype=np.float64) / SR
    freq = 44.0 + 96.0 * np.exp(-t * 40.0)
    ph = 2.0 * np.pi * np.cumsum(freq) / SR
    return np.tanh(np.sin(ph) * 1.2) * np.minimum(1.0, t / 0.003) * np.exp(-t * 16.0)


def brush_hat(rng, dur=0.065, open_h=False):
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float64) / SR
    noise = rng.standard_normal(n)
    hp = np.concatenate([[0.0, 0.0], np.diff(noise, n=2)]) * 0.42
    return hp * np.exp(-t * (18.0 if open_h else 55.0)) * np.minimum(1.0, t / 0.002)


def wood_rim(rng, dur=0.045, pitch=1.0):
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float64) / SR
    s = np.sin(2.0 * np.pi * 840.0 * pitch * t) * 0.6 + np.sin(2.0 * np.pi * 1760.0 * pitch * t) * 0.4
    return (s * np.exp(-t * 68.0) + rng.standard_normal(n) * np.exp(-t * 180.0) * 0.14) * np.minimum(1.0, t / 0.001)


def foley_stamp(rng, dur=0.22):
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float64) / SR
    thud = np.sin(2.0 * np.pi * (108.0 - 58.0 * t) * t) * np.exp(-t * 24.0) * 0.85
    slap = rng.standard_normal(n) * np.exp(-t * 88.0) * 0.28
    return np.tanh((thud + slap) * 1.2) * np.minimum(1.0, t / 0.0015)


def foley_paper_rip(rng, dur=0.28):
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float64) / SR
    u = t / dur
    raw = rng.standard_normal(n)
    bp = (np.convolve(raw, np.ones(8) / 8, mode="same") - np.convolve(raw, np.ones(34) / 34, mode="same")) * 2.5
    return bp * (np.maximum(0.0, np.sin(np.pi * u)) ** 1.3) * 0.65


def foley_register_bell(dur=0.60, pitch=1.0):
    t = np.arange(int(dur * SR), dtype=np.float64) / SR
    s = (
        np.sin(2.0 * np.pi * 2093.0 * pitch * t) * 0.55 * np.exp(-t * 5.2)
        + np.sin(2.0 * np.pi * 4186.0 * pitch * t) * 0.28 * np.exp(-t * 9.5)
        + np.sin(2.0 * np.pi * 6279.0 * pitch * t) * 0.12 * np.exp(-t * 18.0)
    )
    return s * np.minimum(1.0, t / 0.001)


def foley_gear_clank(rng, dur=0.12, pitch=1.0):
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float64) / SR
    s = (
        np.sin(2.0 * np.pi * 520.0 * pitch * t) * 0.55 * np.exp(-t * 36.0)
        + np.sin(2.0 * np.pi * 1280.0 * pitch * t) * 0.30 * np.exp(-t * 62.0)
        + rng.standard_normal(n) * np.exp(-t * 160.0) * 0.20
    )
    return s * np.minimum(1.0, t / 0.001)


def foley_rising_swell(dur=1.4):
    t = np.arange(int(dur * SR), dtype=np.float64) / SR
    u = t / dur
    freq = 261.63 * (2.0 ** (u * 1.5))
    ph = 2.0 * np.pi * np.cumsum(freq) / SR
    env = (u ** 1.4) * np.minimum(1.0, (1.0 - u) * 8.0)
    return (np.sin(ph) * 0.65 + np.sin(ph * 2.0) * 0.25) * env


def reverb(buf, wet=0.16):
    out = buf.copy()
    for d_s, g, c in [(0.024, 0.36, -0.3), (0.052, 0.24, 0.32), (0.090, 0.14, -0.22)]:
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

    cursor = 0.20
    scenes_meta = []
    all_words = []
    vo_clips = []

    for idx, seg in enumerate(ep["segments"]):
        sid = seg["id"]
        wmeta = json.load(open(os.path.join(AUDIO_DIR, f"vo_{sid}_words.json"), encoding="utf-8"))
        wav_arr = decode_mp3_to_float(os.path.join(AUDIO_DIR, f"vo_{sid}.mp3"))
        speech_end = max(w["offset_s"] + w["duration_s"] for w in wmeta["words"])

        # Crisp 0.42s red chapter flash before Acts 02..09 (Act 10 opens straight on archival front page!)
        chapter_card_dur = 0.42 if 1 <= idx <= 8 else 0.0
        scene_start = cursor
        vo_start = round(scene_start + chapter_card_dur + (0.08 if idx > 0 else 0.0), 3)
        tail_pad = 0.30 if idx < len(ep["segments"]) - 1 else 2.40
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
            "chapter_card_end": round(scene_start + chapter_card_dur, 3),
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

    # Print compact scene + key token timing guide
    for sc in scenes_meta:
        toks = " ".join(f"[{i}:{w['text']}@{w['t0']:.2f}]" for i, w in enumerate(sc["words"]))
        print(f"ACT {sc['id']} ({sc['start']:.2f}-{sc['end']:.2f}s, ch_end={sc['chapter_card_end']:.2f}): {toks[:220]}...")

    # --- Build Audio Tracks ---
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

    # --- Editorial Jazz-Funk Magazine BGM with harmonic bridge progression across 10 acts ---
    rng = np.random.default_rng(19302)
    beat = 0.500
    bar = 2.000
    n_bars = int(np.ceil(total_dur / bar))
    chords_a = [
        [60, 64, 67, 71, 74],  # Cmaj9
        [57, 60, 64, 67, 71],  # Am9
        [53, 57, 60, 64, 67],  # Fmaj9
        [55, 59, 62, 65, 69],  # G13
    ]
    chords_b = [
        [62, 65, 69, 72, 76],  # Dm9
        [55, 59, 62, 65, 69],  # G13
        [64, 67, 71, 74, 78],  # Em9
        [57, 61, 64, 67, 71],  # A13
    ]
    walk_a = [48, 45, 41, 43]
    walk_b = [50, 43, 52, 45]
    walk_pat = [0, 4, 7, 5]
    final_scene_t = scenes_meta[-1]["start"]
    crisis_t0, crisis_t1 = scenes_meta[6]["start"], scenes_meta[6]["end"]

    for b in range(n_bars):
        tb = b * bar
        if tb >= total_dur - 0.1:
            break
        is_epilogue = tb >= final_scene_t
        is_crisis = crisis_t0 <= tb < crisis_t1
        use_b = ((b // 8) % 2 == 1) and not is_epilogue
        ch_bank = chords_b if use_b else chords_a
        wk_bank = walk_b if use_b else walk_a
        ch = chords_a[0] if (b >= n_bars - 2) else ch_bank[b % 4]
        rt = walk_a[0] if (b >= n_bars - 2) else wk_bank[b % 4]

        for j, m in enumerate(ch):
            add_stereo(bgm_buf, tb + j * 0.02, rhodes(m2hz(m), bar * 0.96), 0.14 if not is_epilogue else 0.19, -0.25 + 0.125 * j)

        if not is_epilogue:
            for q in range(4):
                tq = tb + q * beat
                add_stereo(bgm_buf, tq, upright_bass(m2hz(rt - 12 + walk_pat[q]), beat * 0.92), 0.28, -0.05)
                add_stereo(bgm_buf, tq, brush_hat(rng, 0.065, open_h=(q == 3)), 0.16, 0.25)
                if q in (1, 3):
                    add_stereo(bgm_buf, tq + beat * 0.65, brush_hat(rng, 0.048), 0.12, 0.25)
                    add_stereo(bgm_buf, tq, wood_rim(rng, 0.045, 1.15 if is_crisis else 1.0), 0.21, -0.16)
                if q in (0, 2):
                    add_stereo(bgm_buf, tq, soft_kick(0.18), 0.35 if is_crisis else 0.33, 0.0)
            add_stereo(bgm_buf, tb + beat * 0.5, marimba(m2hz(ch[3] + 12), 0.45), 0.14, 0.24)
            add_stereo(bgm_buf, tb + beat * 2.5, marimba(m2hz(ch[2] + 12), 0.45), 0.14, -0.24)
        else:
            add_stereo(bgm_buf, tb, upright_bass(m2hz(rt - 12), min(bar, total_dur - tb)), 0.24, 0.0)
            if b == n_bars - 1:
                for j, m in enumerate([72, 76, 79, 83]):
                    add_stereo(bgm_buf, tb + j * 0.06, marimba(m2hz(m), 1.6), 0.16, -0.22 + 0.14 * j)

    bgm_buf = reverb(bgm_buf, 0.17)

    # --- Word-Aligned Tactile Foley across all 10 Acts ---
    def find_word(scene_id, substr):
        for w in all_words:
            if w["scene"] == scene_id and substr in w["text"]:
                return w["t0"]
        return None

    for sc in scenes_meta[1:]:
        add_stereo(foley_buf, sc["start"], foley_paper_rip(rng, 0.28), 0.36, 0.0)
        if sc["chapter_card_end"] > sc["start"]:
            add_stereo(foley_buf, sc["start"] + 0.03, foley_stamp(rng, 0.20), 0.32, 0.0)

    cue_map = [
        ("01", "八十四", foley_stamp(rng, 0.22), 0.38, 0.0),
        ("01", "机器", foley_gear_clank(rng, 0.14, 0.9), 0.34, 0.15),
        ("01", "巴菲特", foley_register_bell(0.65), 0.25, 0.0),
        ("02", "可口可乐", foley_register_bell(0.50, 1.1), 0.26, -0.15),
        ("02", "暴跌", foley_stamp(rng, 0.22), 0.44, 0.0),
        ("02", "农场", foley_paper_rip(rng, 0.24), 0.32, 0.15),
        ("03", "拒", foley_stamp(rng, 0.24), 0.46, 0.0),
        ("03", "哥伦比亚", foley_paper_rip(rng, 0.26), 0.32, -0.15),
        ("03", "免费", foley_register_bell(0.55, 0.95), 0.26, 0.10),
        ("04", "腰斩", foley_stamp(rng, 0.22), 0.42, -0.15),
        ("04", "收银台", foley_register_bell(0.60, 1.0), 0.32, 0.10),
        ("04", "运通卡", foley_gear_clank(rng, 0.12, 1.3), 0.34, 0.0),
        ("04", "四成", foley_stamp(rng, 0.24), 0.44, 0.12),
        ("05", "赌气", foley_gear_clank(rng, 0.15, 0.8), 0.36, -0.10),
        ("05", "查理", foley_paper_rip(rng, 0.26), 0.32, 0.10),
        ("05", "护城河", foley_stamp(rng, 0.22), 0.38, 0.0),
        ("06", "十亿", foley_register_bell(0.60, 1.0), 0.30, 0.0),
        ("06", "七亿", foley_register_bell(0.65, 1.18), 0.32, 0.15),
        ("06", "本金", foley_stamp(rng, 0.22), 0.40, 0.0),
        ("07", "老头", foley_stamp(rng, 0.22), 0.40, -0.15),
        ("07", "崩盘", foley_paper_rip(rng, 0.30), 0.44, 0.0),
        ("07", "支票", foley_stamp(rng, 0.24), 0.46, 0.15),
        ("07", "买入", foley_register_bell(0.60, 0.92), 0.28, 0.0),
        ("08", "苹果", foley_paper_rip(rng, 0.24), 0.32, 0.0),
        ("08", "一千亿", foley_register_bell(0.70, 1.25), 0.34, 0.0),
        ("08", "纪录", foley_stamp(rng, 0.24), 0.44, 0.0),
        ("09", "五十", foley_rising_swell(1.6), 0.28, 0.0),
        ("09", "五万五千", foley_register_bell(0.75, 1.15), 0.32, 0.0),
        ("09", "五万五千", foley_stamp(rng, 0.24), 0.44, 0.0),
        ("10", "老", foley_paper_rip(rng, 0.22), 0.26, -0.15),
        ("10", "麦当劳", foley_paper_rip(rng, 0.22), 0.26, 0.15),
        ("10", "时间", foley_stamp(rng, 0.26), 0.44, 0.0),
    ]
    for sid, sub, sig, g, pan in cue_map:
        tw = find_word(sid, sub)
        if tw is not None:
            add_stereo(foley_buf, tw, sig, g, pan)

    foley_buf = reverb(foley_buf, 0.12)

    bgm_rms = float(np.sqrt(np.mean(bgm_buf ** 2) + 1e-12))
    bgm_norm = bgm_buf * (10.0 ** (-19.2 / 20.0) / bgm_rms)

    master = vo_buf * 1.12 + bgm_norm * bgm_duck[:, None] + foley_buf * 0.52
    bgm_only = bgm_norm * 1.25 + foley_buf * 0.45

    def finalize(buf, target_db=-17.2):
        fi, fo = int(0.015 * SR), int(1.2 * SR)
        buf[:fi] *= np.linspace(0.0, 1.0, fi)[:, None]
        buf[-fo:] *= np.linspace(1.0, 0.0, fo)[:, None]
        r = float(np.sqrt(np.mean(buf ** 2) + 1e-12))
        buf *= (10.0 ** (target_db / 20.0)) / r
        return 0.89 * np.tanh(buf / 0.89)

    master = finalize(master, -17.0)
    bgm_only = finalize(bgm_only, -17.2)

    p_m = os.path.join(BASE, "buffett_v2_master.wav")
    p_b = os.path.join(BASE, "buffett_v2_bgm_only.wav")
    save_wav(p_m, master)
    save_wav(p_b, bgm_only)
    for lbl, p, a in [("Master", p_m, master), ("BGM-Only", p_b, bgm_only)]:
        rms = 20.0 * np.log10(float(np.sqrt(np.mean(a ** 2) + 1e-12)))
        pk = 20.0 * np.log10(float(np.max(np.abs(a)) + 1e-12))
        print(f"{lbl:8s}: {p} | RMS={rms:.2f} dB | Peak={pk:.2f} dBFS")


if __name__ == "__main__":
    main()
