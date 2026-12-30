"""
M53 Studios — Procedural Stereo Broadcast SFX Engine (Zero External Audio Files)
--------------------------------------------------------------------------------
Synthesizes 6 royalty-free 48kHz stereo broadcast cues purely in NumPy:
  - whoosh_in   : airy swept whoosh + warm sub-thump (stereo pan L -> R)
  - whoosh_out  : quick downward-swept exit breath (stereo pan R -> L)
  - fact_check  : warm glass double-chime (E5 -> B5)
  - cash_impact : cinema sub drop + golden shimmer chord (C6, E6, G6, D7)
  - pop_tick    : subtle UI pop tick
  - intro_pop   : punchy opening accent (air + chime + sub)
"""
import numpy as np


def _bandpass_noise(n, sr, f_lo, f_hi, seed=42):
    rng = np.random.default_rng(seed)
    noise = rng.standard_normal(n).astype(np.float64)
    freqs = np.fft.rfftfreq(n, 1.0 / sr)
    spec = np.fft.rfft(noise)
    mask = np.exp(-0.5 * ((freqs - 0.5 * (f_lo + f_hi)) / max(40.0, 0.35 * (f_hi - f_lo))) ** 2)
    out = np.fft.irfft(spec * mask, n=n)
    mx = np.max(np.abs(out)) + 1e-9
    return (out / mx).astype(np.float32)


def sfx_whoosh_in(sr=48000, dur=0.28):
    n = int(sr * dur)
    t = np.linspace(0, dur, n, endpoint=False)
    air = _bandpass_noise(n, sr, 420, 2600, seed=11)
    env = np.sin(np.pi * (t / dur) ** 0.72) ** 1.4
    freq = 280 + 720 * (t / dur) ** 1.5
    phase = 2 * np.pi * np.cumsum(freq) / sr
    sweep = 0.22 * np.sin(phase) * env
    th_env = np.exp(-((t - 0.13) / 0.045) ** 2)
    thump = 0.45 * np.sin(2 * np.pi * (105 - 35 * (t / dur)) * t) * th_env
    mono = (0.55 * air * env + sweep + thump).astype(np.float32)
    pan = np.linspace(0.38, 0.62, n, dtype=np.float32)
    return np.stack([mono * (1 - pan) * 1.4, mono * pan * 1.4], axis=0)


def sfx_whoosh_out(sr=48000, dur=0.20):
    n = int(sr * dur)
    t = np.linspace(0, dur, n, endpoint=False)
    air = _bandpass_noise(n, sr, 300, 1900, seed=23)
    env = np.sin(np.pi * (t / dur)) ** 1.3
    mono = (0.42 * air * env).astype(np.float32)
    pan = np.linspace(0.60, 0.40, n, dtype=np.float32)
    return np.stack([mono * (1 - pan) * 1.3, mono * pan * 1.3], axis=0)


def sfx_fact_check_ding(sr=48000, dur=0.48):
    n = int(sr * dur)
    t = np.linspace(0, dur, n, endpoint=False)

    def note(t_arr, t0, f0, amp, dec):
        dt = np.maximum(0.0, t_arr - t0)
        active = (t_arr >= t0).astype(np.float32)
        attack = np.minimum(1.0, dt / 0.008)
        env = active * attack * np.exp(-dt * dec)
        sig = np.sin(2 * np.pi * f0 * dt) + 0.28 * np.sin(2 * np.pi * (2 * f0) * dt) * np.exp(-dt * (dec * 1.8))
        return amp * sig * env

    left = note(t, 0.00, 659.25, 0.55, 8.5) + note(t, 0.068, 987.77, 0.65, 6.5)
    right = note(t, 0.00, 659.25, 0.48, 8.5) + note(t, 0.072, 987.77, 0.72, 6.5)
    return np.stack([left, right], axis=0).astype(np.float32)


def sfx_cash_impact(sr=48000, dur=0.62):
    n = int(sr * dur)
    t = np.linspace(0, dur, n, endpoint=False)
    sub_f = 135.0 * np.exp(-t * 7.0) + 46.0
    sub_ph = 2 * np.pi * np.cumsum(sub_f) / sr
    sub = 0.62 * np.sin(sub_ph) * np.exp(-t * 7.5) * np.minimum(1.0, t / 0.006)
    bells_l = np.zeros(n, dtype=np.float64)
    bells_r = np.zeros(n, dtype=np.float64)
    chord = [
        (0.00, 1046.5, 0.30, 0.45),
        (0.028, 1318.5, 0.28, 0.55),
        (0.056, 1568.0, 0.26, 0.40),
        (0.088, 2349.3, 0.20, 0.65),
    ]
    for t0, f0, amp, pan in chord:
        dt = np.maximum(0.0, t - t0)
        act = (t >= t0).astype(np.float64)
        env = act * np.minimum(1.0, dt / 0.005) * np.exp(-dt * 5.8)
        s = amp * (np.sin(2 * np.pi * f0 * dt) + 0.2 * np.sin(2 * np.pi * 2 * f0 * dt)) * env
        bells_l += s * (1.0 - pan) * 1.4
        bells_r += s * pan * 1.4
    return np.stack([(sub + bells_l).astype(np.float32), (sub + bells_r).astype(np.float32)], axis=0)


def sfx_pop_tick(sr=48000, dur=0.075):
    n = int(sr * dur)
    t = np.linspace(0, dur, n, endpoint=False)
    f = 860.0 * np.exp(-t * 24.0) + 290.0
    ph = 2 * np.pi * np.cumsum(f) / sr
    env = np.minimum(1.0, t / 0.003) * np.exp(-t * 48.0)
    mono = (0.65 * np.sin(ph) * env).astype(np.float32)
    return np.stack([mono, mono], axis=0)


def sfx_intro_pop(sr=48000, dur=0.36):
    n = int(sr * dur)
    t = np.linspace(0, dur, n, endpoint=False)
    air = _bandpass_noise(n, sr, 600, 3200, seed=77)
    env = np.exp(-((t - 0.14) / 0.08) ** 2)
    chime = (
        0.35
        * np.sin(2 * np.pi * 880.0 * np.maximum(0, t - 0.10))
        * (t >= 0.10)
        * np.exp(-np.maximum(0, t - 0.10) * 9.0)
    )
    sub = 0.48 * np.sin(2 * np.pi * 92.0 * t) * np.exp(-((t - 0.12) / 0.04) ** 2)
    mono = (0.38 * air * env + chime + sub).astype(np.float32)
    return np.stack([mono * 0.95, mono * 1.05], axis=0)


SFX_BUILDERS = {
    "whoosh_in": sfx_whoosh_in,
    "whoosh_out": sfx_whoosh_out,
    "fact_check": sfx_fact_check_ding,
    "cash_impact": sfx_cash_impact,
    "pop_tick": sfx_pop_tick,
    "intro_pop": sfx_intro_pop,
}


def mix_sfx(mix_stereo, events, sr=48000):
    """Mix procedural stereo SFX into a (2, N) float32 audio buffer.

    events: list of (t_rel_sec, sfx_name, gain_linear)
    """
    out = mix_stereo.copy()
    cache = {}
    n_tot = out.shape[1]
    for t_rel, name, gain in events:
        if t_rel < 0:
            continue
        if name not in cache:
            cache[name] = SFX_BUILDERS[name](sr=sr)
        sig = cache[name] * float(gain)
        idx = int(round(t_rel * sr))
        if idx >= n_tot:
            continue
        end = min(n_tot, idx + sig.shape[1])
        out[:, idx:end] += sig[:, : end - idx]
    return out
