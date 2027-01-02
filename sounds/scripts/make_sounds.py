"""python3 sounds/scripts/make_sounds.py   makes the three sounds of the hotel from nothing but numbers, and writes them as .mp3.

No recording and no sample is used: every sound is added up here from sine waves and noise, and the music is an own tune.
fountain and lobby-music repeat without a gap: each file holds EDGE seconds more at both ends, so a player loops from EDGE to EDGE + its length."""
import subprocess, wave
from pathlib import Path

import numpy as np

HERE, SR, EDGE = Path(__file__).resolve().parents[1], 44100, .25
rng = np.random.default_rng(7)


def write(name, x, loop, rate, peak):
    """x: samples in one or two columns. A sound that repeats gets its own end in front and its own start behind."""
    x = np.atleast_2d(x.T).T; x = x * peak / np.abs(x).max()
    if loop:
        e = int(EDGE * SR); x = np.vstack([x[-e:], x, x[:e]])
    wav = HERE / f'{name}.wav'
    with wave.open(str(wav), 'wb') as w:
        w.setnchannels(x.shape[1]); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype('<i2').tobytes())
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', wav, '-map_metadata', '-1', '-b:a', rate, HERE / f'{name}.mp3'], check=True)
    wav.unlink(); print(name, f'{len(x) / SR:.2f} s', f'{(HERE / f"{name}.mp3").stat().st_size / 1024:.0f} KB')


def noise(n, low, high, slope=0.):
    """Noise between two pitches that fits end to start. slope: how much weaker the high part is."""
    f = np.fft.rfftfreq(n, 1 / SR); g = np.zeros(len(f)); k = f > 0
    g[k] = 1 / (1 + (low / f[k]) ** 4) / (1 + (f[k] / high) ** 4) * (f[k] / 1000) ** -slope
    x = np.fft.irfft(g * np.exp(2j * np.pi * rng.random(len(f))), n); return x / np.abs(x).max()


def room(x, seconds, wet, dark):
    """The echo of a room, wrapped round so that it also fits end to start."""
    n = len(x); t = np.arange(n) / SR; out = []
    for c in range(2):
        tail = rng.standard_normal(n) * np.exp(-6.9 * t / seconds) * (t < seconds * 1.2); tail[:int(.012 * SR)] = 0
        F = np.fft.rfft(tail); F /= np.sqrt((tail ** 2).sum()); F *= 1 / (1 + (np.fft.rfftfreq(n, 1 / SR) / dark) ** 2)
        out.append(x[:, c] + wet * np.fft.irfft(np.fft.rfft(x[:, c]) * F, n))
    return np.stack(out, 1)


def add(x, at, note, left=.5):
    """Lay one note in at a time in seconds; what runs over the end goes on at the start."""
    i = (int(at * SR) + np.arange(len(note))) % len(x)
    np.add.at(x[:, 0], i, note * np.cos(left * np.pi / 2)); np.add.at(x[:, 1], i, note * np.sin(left * np.pi / 2))


def fountain(seconds=9):
    """Thin jets falling into a stone bowl: a soft rush, and many small drops that each ring as an air bubble does."""
    n = int(seconds * SR); t = np.arange(n) / SR; x = np.zeros((n, 2))
    swell = 1 + .16 * np.sin(2 * np.pi * 2 * t / seconds) + .10 * np.sin(2 * np.pi * 5 * t / seconds + 1)
    for c in range(2): x[:, c] = (.20 * noise(n, 350, 2600, .5) + .07 * noise(n, 2500, 9000)) * swell
    for _ in range(int(seconds * 75)):
        f = np.exp(rng.normal(np.log(1150), .48)); d = rng.uniform(.012, .05) * (900 / f) ** .5; u = np.arange(int(d * 6 * SR)) / SR
        add(x, rng.uniform(0, seconds), rng.uniform(.02, 1) ** 2 * .20 * np.sin(2 * np.pi * f * (u + rng.uniform(.5, 3) * u * u)) * np.exp(-u / d) * np.minimum(1, u / .0015), rng.uniform(.15, .85))
    write('fountain', room(x, .9, .25, 4000), True, '80k', .6)


def bell():
    """The lift is here: two soft notes, the second one lower."""
    n = int(2.6 * SR); x = np.zeros((n + SR, 2))
    for at, f, g in ((0, 1318.5, 1), (.42, 1046.5, .9)):
        u = np.arange(int(1.9 * SR)) / SR; note = sum(a * np.sin(2 * np.pi * f * k * u) * np.exp(-u / d) for k, a, d in ((1, 1, .55), (2, .22, .32), (2.76, .20, .16), (5.4, .07, .06), (.5, .12, .5)))
        add(x, at, g * note * np.minimum(1, u / .003) * np.minimum(1, (1.9 - u) / .5))
    x = room(x, .8, .16, 5000)[:n]; x[-SR // 4:] *= np.linspace(1, 0, SR // 4)[:, None]
    write('lift-bell', x.mean(1), False, '64k', .6)


def music():
    """Quiet lobby music: sixteen slow bars for an electric piano, a soft bass and a few notes on top."""
    beat = 60 / 69; bar = 4 * beat; L = 16 * bar; x = np.zeros((int(round(L * SR)), 2)); hz = lambda m: 440 * 2 ** ((m - 69) / 12)

    def piano(m, long, loud):
        f = hz(m); u = np.arange(int(min(long + 1.2, 6) * SR)) / SR; d = 2.6 * (60 / m) ** 1.5
        y = np.sin(2 * np.pi * f * u + (1.1 * loud + .25) * np.exp(-u / (d * .35)) * np.sin(2 * np.pi * f * u)) + .10 * loud * np.sin(2 * np.pi * f * 7.0 * u) * np.exp(-u / .07)
        return loud * y * np.exp(-u / d) * np.minimum(1, u / .004) * (1 / (1 + np.exp((u - long) * 9)))

    def bass(m, long):
        f = hz(m); u = np.arange(int((long + .25) * SR)) / SR
        return (np.sin(2 * np.pi * f * u) + .35 * np.sin(4 * np.pi * f * u) * np.exp(-u / .35) + .12 * np.sin(6 * np.pi * f * u) * np.exp(-u / .15)) * np.exp(-u / 1.5) * np.minimum(1, u / .012) / (1 + np.exp((u - long) * 30))

    bars = [(38, (54, 57, 61, 64)), (35, (50, 54, 57, 61)), (43, (54, 57, 59, 62)), (45, (55, 59, 61, 66)),       # Dmaj9  Bm9  Gmaj9  A13
            (42, (52, 57, 61, 64)), (35, (50, 54, 57, 61)), (40, (55, 59, 62, 66)), (45, (55, 57, 62, 64)),       # F#m7  Bm9  Em9  A sus
            (43, (54, 57, 59, 62)), (43, (52, 55, 58, 62)), (42, (52, 57, 61, 64)), (35, (51, 57, 60, 63)),       # Gmaj9  Gm6  F#m7  B7
            (40, (55, 59, 62, 66)), (45, (55, 59, 61, 66)), (38, (54, 57, 61, 64)), (45, (55, 57, 62, 64))]       # Em9  A13  Dmaj9  A sus
    for b, (low, chord) in enumerate(bars):
        at = b * bar; add(x, at, .42 * bass(low, 1.7 * beat)); add(x, at + 2.5 * beat, .30 * bass(low + (7 if b % 2 else 12), 1.2 * beat))
        for when, long, loud in ((0, 2.3, .20), (2.5, 1.2, .13)) if b % 4 != 3 else ((0, 1.3, .18), (1.5, .8, .11), (3, 1, .12)):
            for i, m in enumerate(chord): add(x, at + when * beat + i * .016 + rng.uniform(0, .008), piano(m, long * beat, loud * rng.uniform(.85, 1.1)), .35 + .1 * i)
    tune = [(0, 1, 78, 1.5), (0, 3, 76, 1), (1, 0, 73, 2.5), (2, 1, 74, .5), (2, 1.5, 76, .5), (2, 2, 78, 2), (3, 1, 76, 2.5), (4, 1.5, 73, .5), (4, 2, 76, 1.5), (5, 0, 74, 1), (5, 1.5, 73, .5), (5, 2, 69, 2),
            (6, 1, 71, 1), (6, 2, 74, 1), (6, 3, 78, 1), (7, 0, 76, 3), (8, 1, 83, 1.5), (8, 3, 81, 1), (9, 0, 79, 1), (9, 1.5, 82, .5), (9, 2, 79, 2), (10, 1, 81, 1), (10, 2, 76, 2), (11, 1, 75, .5), (11, 1.5, 78, .5), (11, 2, 81, 2),
            (12, 0, 79, 1.5), (12, 2, 78, .5), (12, 2.5, 74, 1.5), (13, 1, 73, 1), (13, 2, 71, 2), (14, 0, 69, 1), (14, 1.5, 73, .5), (14, 2, 78, 2), (15, 1, 76, 2.5)]
    for b, k, m, long in tune: add(x, b * bar + k * beat + rng.uniform(.005, .025), piano(m, long * beat, .17 * rng.uniform(.9, 1.1)), .68)
    for b in range(16):                                            # a brush on a drum, hardly there
        for k in range(8):
            u = np.arange(int(.12 * SR)) / SR; h = np.diff(rng.standard_normal(len(u) + 1)) * np.exp(-u / (.030 if k % 4 == 2 else .016)) * np.minimum(1, u / .004)
            add(x, b * bar + (k / 2 + (.07 if k % 2 else 0)) * beat, (.011 if k % 4 == 2 else .0055) * h, .42)
    write('lobby-music', room(x, 2.2, .30, 3000), True, '96k', .75); print('one round of the tune:', round(L, 3), 's')


if __name__ == '__main__':
    fountain(); bell(); music()
