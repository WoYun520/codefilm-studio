# CodeFilm Studio — Beat-Synced Audio & Procedural Foley Design

Every CodeFilm Studio deliverable ships **two loudness-matched 1080p60 MP4 masters**:
1. **`<name>_1080p60.mp4`** — Music bed + key-matched procedural foley SFX (`RMS ~-17.3 to -17.5 dB`, `Peak <= -1.5 dBFS`, zero clipping)
2. **`<name>_bgm_only_1080p60.mp4`** — Clean music bed only (matched RMS, video stream-copied via `-c:v copy` in <1s)

## 1. Soundtrack Sourcing & Screening
- **Option A — Suno Pro V6 (Recommended)**:
  - Always use `duration: 42, duration_strict: false, instrumental: true` with **zero artist or brand names** in the style prompt so Suno produces a natural full-length evolving composition (~41–44s) rather than truncating early.
  - Screen takes via `suno.audio-analysis` (verify `instrumental / no voice`, exact BPM, musical key, and section boundaries). Reject any take with accidental vocals.
- **Option B — Any Local Audio File (`.wav` / `.mp3` / `.webm` / `.m4a`)**:
  - Run `python3 scripts/beat_probe.py <input> suno_48k.wav` to extract exact `T_START` onset, `BPM`, `BAR` duration, and the bar-by-bar RMS energy curve.
  - Align major narrative escalations (e.g. breakout shock, palette reveal, finale lockup) directly to the track's real bar transitions and natural resolution chord!

## 2. Key-Matched Procedural Foley Rules (Python + NumPy, 48 kHz Stereo)
- **Strict Harmonic Key Lock**: Every tonal chime, marimba hit, 1-bit blip, or sub-bass pulse MUST use frequencies strictly inside the BGM's detected musical key (e.g. C Major for `19-crank-1bit-handheld`, D Major for `08-editorial-teal-search`, F Major for `27-gamified-candy-3d`, C Minor for `25-amber-quant-terminal`).
- **NaN-Proof Envelopes**: Whenever raising a trigonometric envelope to a fractional power, always guard floating-point precision:
  ```python
  env = np.maximum(0.0, np.sin(np.pi * u)) ** 1.5
  ```
- **Soft-Clip Broadcast Headroom**: Normalize the BGM bed to `-17.4 dB` RMS, layer tasteful spatialized foley (`pan ∈ [-0.45, +0.45]`), and apply a gentle `tanh` soft-limiter ceiling at `0.91` (`-0.8 dBFS`) before PCM16 export.
- **Verify After Mux**: Confirm `ffmpeg -i <out.mp4> -af volumedetect -f null -` reports `mean_volume` between `-18.5 dB` and `-16.5 dB` with `max_volume <= -1.0 dB`.
