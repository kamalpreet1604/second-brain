"""Render the draft Wylth reel (1080x1920, 30 fps) from script.md beats.

Voiceover: Windows built-in System.Speech TTS (one WAV per beat).
Video: Pillow frames piped into ffmpeg (bundled by imageio-ffmpeg).
Run:  python render_reel.py
"""
import math
import random
import subprocess
import wave
from pathlib import Path

import imageio_ffmpeg
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).parent
TMP = HERE / "_build"
TMP.mkdir(exist_ok=True)
W, H, FPS = 1080, 1920, 30
FONT_B = "C:/Windows/Fonts/segoeuib.ttf"
FONT_R = "C:/Windows/Fonts/segoeui.ttf"

BG = (11, 16, 32)
RED_BG = (48, 10, 14)
WHITE = (245, 247, 250)
MUTED = (160, 170, 190)
ACCENT = (62, 207, 142)   # calm green
AMBER = (255, 176, 32)
RED = (240, 68, 56)

BEATS = [
    dict(kind="hook", voice="Mutual fund distributor? You're still running your business on Excel and WhatsApp.",
         title="MFDs: your Excel is costing you clients"),
    dict(kind="chaos", voice="A normal Monday: a dozen statements, forty messages, and one client quietly about to redeem.",
         title="12 statements. 40 pings.\n1 client leaving."),
    dict(kind="card", voice="With Wylth, every client lives on one screen. Holdings, SIPs, everything.",
         title="Client 360", sub="Every client. One screen."),
    dict(kind="cart", voice="Buy, switch or redeem for many clients from one cart, and see XIRR and capital-gains tax before you order.",
         title="One cart. Many clients.", sub="XIRR + LTCG/STCG shown before you order"),
    dict(kind="churn", voice="Its AI churn predictor flags the client who's about to leave, before they do.",
         title="AI churn alert", sub="Know before they redeem"),
    dict(kind="multi", voice="And offer F Ds, bonds, insurance and loans, all in your own branded app.",
         title="Your brand. 15 products.", sub="FDs · Bonds · Insurance · Loans"),
    dict(kind="close", voice="Less admin. More advice. Wylth: mutual fund first, multi-asset ready.",
         title="Less admin.\nMore advice.", sub="Wylth · Mutual fund first · Multi asset ready"),
]


def tts(text: str, out: Path) -> None:
    ps = (
        "Add-Type -AssemblyName System.Speech;"
        "$s=New-Object System.Speech.Synthesis.SpeechSynthesizer;"
        "$v=$s.GetInstalledVoices()|%{$_.VoiceInfo}|?{$_.Culture.Name -eq 'en-IN'}|select -First 1;"
        "if($v){$s.SelectVoice($v.Name)}else{$s.SelectVoice('Microsoft Zira Desktop')};$s.Rate=2;"
        f"$s.SetOutputToWaveFile('{out}');$s.Speak(\"{text}\");$s.Dispose()"
    )
    subprocess.run(["powershell", "-NoProfile", "-Command", ps], check=True)


def font(size, bold=True):
    return ImageFont.truetype(FONT_B if bold else FONT_R, size)


def wrap(draw, text, f, maxw):
    lines = []
    for para in text.split("\n"):
        cur = ""
        for word in para.split():
            t = (cur + " " + word).strip()
            if draw.textlength(t, font=f) <= maxw:
                cur = t
            else:
                lines.append(cur)
                cur = word
        lines.append(cur)
    return lines


def text_block(draw, text, f, y, fill, alpha=1.0, maxw=W - 160, bg=BG):
    col = tuple(int(bg[i] + (fill[i] - bg[i]) * alpha) for i in range(3))
    lh = int(f.size * 1.18)
    for i, line in enumerate(wrap(draw, text, f, maxw)):
        tw = draw.textlength(line, font=f)
        draw.text(((W - tw) / 2, y + i * lh), line, font=f, fill=col)
    return y + lh * len(wrap(draw, text, f, maxw))


def ease(t):
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3


def rr(draw, box, r, fill, outline=None, width=0):
    draw.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)


def draw_sheet(d, tint, rng_seed, jitter=0):
    rng = random.Random(rng_seed)
    x0, y0, cw, ch = 60, 620, 160, 56
    for r in range(14):
        for c in range(6):
            v = rng.randint(0, 100)
            col = tuple(min(255, int(tint[i] * 0.5 + v * 0.6)) for i in range(3))
            dx = rng.randint(-jitter, jitter)
            d.rectangle([x0 + c * cw + dx, y0 + r * ch, x0 + c * cw + cw - 4 + dx, y0 + r * ch + ch - 4], fill=col)


def badge(d, x, y, label, s, col=RED):
    if s <= 0:
        return
    r = int(56 * s)
    d.ellipse([x - r, y - r, x + r, y + r], fill=col)
    f = font(int(40 * s))
    tw = d.textlength(label, font=f)
    d.text((x - tw / 2, y - f.size * 0.62), label, font=f, fill=WHITE)


def frame(beat, t, dur, gt):
    k = beat["kind"]
    bg = RED_BG if k in ("hook", "chaos") else BG
    img = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(img)
    a = ease(t / 0.35)

    if k in ("hook", "chaos"):
        draw_sheet(d, (140, 40, 40), int(gt * 6), jitter=4 if k == "hook" else 8)
        labels = ["+12", "+38", "+99", "+7", "+21", "+40"]
        pos = [(860, 700), (220, 900), (760, 1150), (330, 1330), (900, 1420), (520, 1050)]
        for i, (lbl, (x, y)) in enumerate(zip(labels, pos)):
            # first three badges are fully visible on frame 0 so the visual hook fires immediately
            s = 1.0 if (k == "hook" and i < 3) or k == "chaos" else ease((t - i * 0.4) / 0.25)
            badge(d, x, y, lbl, s * (1 + 0.06 * math.sin(gt * 12 + i)))
        # text hook: full opacity from frame 0
        rr(d, [50, 150, W - 50, 520], 36, (0, 0, 0))
        text_block(d, beat["title"], font(92 if k == "hook" else 74), 200 if k == "hook" else 190, WHITE, 1.0 if k == "hook" else a, bg=(0, 0, 0))
        if k == "chaos" and t > 1.6:
            fl = 0.5 + 0.5 * math.sin(gt * 10)
            rr(d, [60, 1640, W - 60, 1780], 24, tuple(int(RED[i] * (0.6 + 0.4 * fl)) for i in range(3)))
            text_block(d, "Client #23 → REDEEM", font(64), 1668, WHITE, 1.0, bg=RED)
        return img

    # common header
    y = 260 - int(60 * (1 - a))
    y = text_block(d, beat["title"], font(110), y, WHITE, a)
    if beat.get("sub"):
        text_block(d, beat["sub"], font(56, False), y + 30, MUTED, ease((t - 0.3) / 0.4))

    if k == "card":
        s = ease((t - 0.4) / 0.5)
        top = 820 + int(120 * (1 - s))
        rr(d, [90, top, W - 90, top + 760], 40, (22, 30, 54), outline=ACCENT, width=4)
        d.ellipse([140, top + 50, 260, top + 170], fill=ACCENT)
        d.text((290, top + 70), "Client 360", font=font(60), fill=WHITE)
        rows = [("Holdings", "consolidated"), ("Live SIPs", "tracked"), ("Goals & risk", "on file"), ("Last contact", "logged")]
        for i, (l, v) in enumerate(rows):
            ra = ease((t - 0.8 - i * 0.25) / 0.3)
            yy = top + 240 + i * 120
            d.text((150, yy), l, font=font(50, False), fill=tuple(int(BG[j] + (MUTED[j] - BG[j]) * ra) for j in range(3)))
            d.text((620, yy), v, font=font(50), fill=tuple(int(BG[j] + (ACCENT[j] - BG[j]) * ra) for j in range(3)))
    elif k == "cart":
        rr(d, [90, 820, W - 90, 1700], 40, (22, 30, 54))
        d.text((150, 860), "Cart · Switch", font=font(58), fill=WHITE)
        for i in range(5):
            ra = ease((t - 0.4 - i * 0.3) / 0.3)
            yy = 980 + i * 110 + int(40 * (1 - ra))
            if ra > 0:
                rr(d, [150, yy, W - 150, yy + 90], 20, tuple(int(22 + 20 * ra) for _ in range(3)))
                d.text((185, yy + 18), f"Client {chr(65 + i)}", font=font(46), fill=WHITE)
                d.text((640, yy + 18), "added", font=font(46, False), fill=ACCENT)
        ta = ease((t - 2.4) / 0.4)
        if ta > 0:
            rr(d, [150, 1560, W - 150, 1660], 20, tuple(int(BG[j] + (ACCENT[j] - BG[j]) * ta) for j in range(3)))
            text_block(d, "Tax + XIRR shown first", font(52), 1578, BG, 1.0, bg=ACCENT)
    elif k == "churn":
        for i in range(3):
            yy = 860 + i * 260
            warn = i == 1 and t > 1.0
            fl = 0.5 + 0.5 * math.sin(gt * 8)
            out = AMBER if warn else (50, 60, 90)
            rr(d, [110, yy, W - 110, yy + 210], 32, (22, 30, 54), outline=out, width=6 if warn else 3)
            d.text((160, yy + 40), ["Client A", "Client B", "Client C"][i], font=font(58), fill=WHITE)
            if warn:
                lbl = "High redemption risk"
                d.text((160, yy + 115), lbl, font=font(46), fill=tuple(int(AMBER[j] * (0.7 + 0.3 * fl)) for j in range(3)))
                badge(d, W - 190, yy + 105, "!", 0.9, AMBER)
            else:
                d.text((160, yy + 115), "Stable", font=font(46, False), fill=ACCENT)
    elif k == "multi":
        rr(d, [260, 760, W - 260, 1720], 60, (22, 30, 54), outline=WHITE, width=4)
        text_block(d, "Your Brand", font(64), 820, WHITE, 1.0, bg=(22, 30, 54), maxw=500)
        chips = ["Mutual Funds", "FDs", "Bonds", "Insurance", "Loans"]
        for i, c in enumerate(chips):
            ra = ease((t - 0.3 - i * 0.35) / 0.3)
            if ra > 0:
                yy = 960 + i * 140
                rr(d, [320, yy, W - 320, yy + 110], 55, tuple(int(22 + (ACCENT[j] - 22) * ra) for j in range(3)))
                text_block(d, c, font(50), yy + 22, BG, 1.0, bg=ACCENT, maxw=400)
    elif k == "close":
        s = ease((t - 0.8) / 0.6)
        rr(d, [W / 2 - 300 * s, 900, W / 2 + 300 * s, 910], 5, ACCENT)
        text_block(d, "Wylth", font(180), 1050, ACCENT, ease((t - 1.2) / 0.5))
        text_block(d, "More time advising.\nLess time on admin.", font(54, False), 1330, MUTED, ease((t - 1.8) / 0.5))
    return img


def main():
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    wavs, durs = [], []
    for i, b in enumerate(BEATS):
        p = TMP / f"vo_{i}.wav"
        tts(b["voice"], p)
        with wave.open(str(p)) as w:
            durs.append(w.getnframes() / w.getframerate())
            params = w.getparams()
        wavs.append(p)

    pad = 0.25
    full = TMP / "vo_full.wav"
    with wave.open(str(full), "wb") as out:
        out.setparams(params)
        silence = b"\x00" * int(params.framerate * pad) * params.sampwidth * params.nchannels
        for p in wavs:
            with wave.open(str(p)) as w:
                out.writeframes(w.readframes(w.getnframes()))
            out.writeframes(silence)

    total = sum(durs) + pad * len(durs)
    print(f"total duration: {total:.1f}s")
    mp4 = HERE / "wylth-reel-draft.mp4"
    cmd = [ff, "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-i", str(full), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-preset", "medium",
           "-c:a", "aac", "-b:a", "160k", "-shortest", str(mp4)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    gt = 0.0
    for b, dur in zip(BEATS, durs):
        n = int((dur + pad) * FPS)
        for f in range(n):
            proc.stdin.write(frame(b, f / FPS, dur + pad, gt).tobytes())
            gt += 1 / FPS
    proc.stdin.close()
    proc.wait()
    # poster frame of the hook for review
    frame(BEATS[0], 0.0, 1, 0).save(HERE / "hook-frame-0.png")
    print("wrote", mp4)


if __name__ == "__main__":
    main()
