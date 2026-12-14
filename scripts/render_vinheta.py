#!/usr/bin/env python3
"""
Renderizador oficial das vinhetas animadas (Intro & Outro) e overlays PNG
da identidade S/N (Sem Número) — Direção 07.

Uso:
  python scripts/render_vinheta.py --ed "ED. 01"
"""

from __future__ import annotations

import argparse
import html
import math
import os
import shutil
import subprocess
import tempfile
import wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

WIDTH = 1080
HEIGHT = 1920
FPS = 30

PAPER = (242, 237, 228)      # #F2EDE4
CHARCOAL = (20, 19, 18)      # #141312
GRAPHITE = (42, 40, 38)      # #2A2826
TAUPE = (168, 159, 145)      # #A89F91
TERRACOTTA = (200, 75, 40)   # #C84B28

GOOGLE_FONTS_LINK = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
    '<link href="https://fonts.googleapis.com/css2?'
    'family=Bricolage+Grotesque:opsz,wght@12..96,400;12..96,700;12..96,800&'
    'family=Instrument+Serif:ital@0;1&'
    'family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">'
)


def find_chrome() -> str:
    candidates = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        shutil.which("google-chrome") or "",
        shutil.which("chromium") or "",
        shutil.which("chrome") or "",
    ]
    for path in candidates:
        if path and Path(path).exists():
            return str(path)
    raise FileNotFoundError("Chrome/Edge nao encontrado para rasterizar fontes.")


def render_html_rgba(
    chrome_exe: str,
    tmp_dir: Path,
    name: str,
    body_html: str,
    width: int,
    height: int,
) -> Image.Image:
    """Renderiza HTML/SVG com Google Fonts sobre preto e branco e extrai RGBA exato."""
    html_black = tmp_dir / f"{name}_b.html"
    html_white = tmp_dir / f"{name}_w.html"
    png_black = tmp_dir / f"{name}_b.png"
    png_white = tmp_dir / f"{name}_w.png"
    profile_dir = tmp_dir / f"prof_{name}"
    profile_dir.mkdir(parents=True, exist_ok=True)

    template = """<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="UTF-8">{fonts}
<style>
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{
  width: {w}px; height: {h}px; overflow: hidden;
  background: {bg};
  -webkit-font-smoothing: antialiased;
}}
</style></head><body>{body}</body></html>"""

    html_black.write_text(
        template.format(fonts=GOOGLE_FONTS_LINK, w=width, h=height, bg="#000000", body=body_html),
        encoding="utf-8",
    )
    html_white.write_text(
        template.format(fonts=GOOGLE_FONTS_LINK, w=width, h=height, bg="#FFFFFF", body=body_html),
        encoding="utf-8",
    )

    for html_path, out_png in ((html_black, png_black), (html_white, png_white)):
        uri = html_path.resolve().as_uri()
        cmd = [
            chrome_exe,
            "--headless=new",
            "--disable-gpu",
            "--hide-scrollbars",
            "--force-device-scale-factor=2",
            f"--user-data-dir={profile_dir}",
            f"--screenshot={out_png}",
            f"--window-size={width},{height}",
            "--virtual-time-budget=4500",
            uri,
        ]
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    im_b = Image.open(png_black).convert("RGB").resize((width, height), Image.Resampling.LANCZOS)
    im_w = Image.open(png_white).convert("RGB").resize((width, height), Image.Resampling.LANCZOS)
    arr_b = np.asarray(im_b, dtype=np.float32) / 255.0
    arr_w = np.asarray(im_w, dtype=np.float32) / 255.0

    diff = np.mean(arr_w - arr_b, axis=2)
    alpha = np.clip(1.0 - diff, 0.0, 1.0)
    rgb = np.where(
        alpha[..., None] > 1e-4,
        np.clip(arr_b / np.maximum(alpha[..., None], 1e-4), 0.0, 1.0),
        0.0,
    )
    rgba = np.dstack([rgb, alpha])
    return Image.fromarray(np.round(rgba * 255.0).astype(np.uint8), mode="RGBA")


def build_stamp_base_svg(dark_mode: bool) -> str:
    bg = "#141312" if dark_mode else "#F2EDE4"
    ink = "#F2EDE4" if dark_mode else "#141312"
    sub = "#A89F91" if dark_mode else "#2A2826"
    border_col = "#A89F91" if dark_mode else "#141312"

    perfs = []
    for x in range(20, 860, 24):
        perfs.append(f'<circle cx="{x}" cy="0" r="7" fill="#000000"/>')
        perfs.append(f'<circle cx="{x}" cy="560" r="7" fill="#000000"/>')
    for y in range(20, 560, 24):
        perfs.append(f'<circle cx="0" cy="{y}" r="7" fill="#000000"/>')
        perfs.append(f'<circle cx="860" cy="{y}" r="7" fill="#000000"/>')
    perf_str = "".join(perfs)

    return f"""
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 560" width="860" height="560">
      <defs>
        <mask id="m_perf">
          <rect width="860" height="560" fill="#FFFFFF"/>
          {perf_str}
        </mask>
      </defs>
      <g mask="url(#m_perf)">
        <rect width="860" height="560" fill="{bg}"/>
        <rect x="26" y="26" width="808" height="508" fill="none" stroke="{border_col}" stroke-opacity="0.45" stroke-width="2"/>
        <text x="54" y="68" fill="{sub}" font-family="'Space Mono', monospace" font-size="18" letter-spacing="2.8">CORREIO EDITORIAL // S/N</text>
        <line x1="54" y1="88" x2="806" y2="88" stroke="{border_col}" stroke-opacity="0.28" stroke-width="1.5"/>

        <g transform="translate(88, 132) scale(1.68)">
          <path d="M26 50 C26 24, 54 14, 80 14 C104 14, 122 26, 124 46 L94 46 C92 37, 84 34, 75 34 C62 34, 56 40, 56 48 C56 59, 70 62, 92 67 C118 73, 132 86, 132 108 C132 135, 108 148, 76 148 C46 148, 22 133, 20 107 L52 107 C54 120, 65 126, 77 126 C91 126, 99 120, 99 110 C99 99, 86 95, 65 90 C39 84, 26 72, 26 50 Z" fill="{ink}"/>
          <path d="M198 146 L198 16 L232 16 L278 97 L278 16 L308 16 L308 146 L274 146 L228 65 L228 146 Z" fill="{ink}"/>
        </g>

        <text x="86" y="486" fill="{ink}" font-family="'Instrument Serif', Georgia, serif" font-style="italic" font-size="58">Sem Número</text>
        <text x="380" y="481" fill="{sub}" font-family="'Space Mono', monospace" font-size="19" letter-spacing="2.4">— @SEMNUMERO.ED</text>
      </g>
    </svg>"""


def build_slash_svg() -> str:
    return """
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 560" width="860" height="560">
      <g transform="translate(88, 132) scale(1.68)">
        <polygon points="184,4 214,4 146,162 116,162" fill="#C84B28"/>
        <circle cx="326" cy="24" r="6" fill="#C84B28"/>
      </g>
    </svg>"""


def build_postmark_svg(ed_compact: str, ink_center: str, fill_circle: str = "none") -> str:
    return f"""
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 220" width="420" height="220">
      <g stroke="#C84B28" stroke-width="3.4" fill="none">
        <path d="M168 62 Q198 44 228 62 T288 62 T348 62 T404 62"/>
        <path d="M168 86 Q198 68 228 86 T288 86 T348 86 T404 86"/>
        <path d="M168 110 Q198 92 228 110 T288 110 T348 110 T404 110"/>
        <path d="M168 134 Q198 116 228 134 T288 134 T348 134 T404 134"/>
      </g>
      <g transform="translate(108, 108) rotate(-11)">
        <circle cx="0" cy="0" r="82" stroke="#C84B28" stroke-width="3.6" fill="{fill_circle}"/>
        <circle cx="0" cy="0" r="68" stroke="#C84B28" stroke-width="1.6" stroke-dasharray="4 5" fill="none"/>
        <text x="0" y="-23" text-anchor="middle" fill="#C84B28" font-family="'Space Mono', monospace" font-size="14" font-weight="700" letter-spacing="2.4">ENDEREÇO</text>
        <text x="0" y="13" text-anchor="middle" fill="{ink_center}" font-family="'Bricolage Grotesque', sans-serif" font-size="34" font-weight="800">S/N</text>
        <text x="0" y="40" text-anchor="middle" fill="#C84B28" font-family="'Space Mono', monospace" font-size="12.5" font-weight="700" letter-spacing="1.8">SEM CEP • {ed_compact}</text>
      </g>
    </svg>"""


def build_serrated_pill_svg(label: str, width: int = 440, height: int = 72) -> str:
    pts_top = []
    pts_bot = []
    step = 16
    for i, x in enumerate(range(0, width + 1, step)):
        y_t = 0 if i % 2 == 1 else 7
        y_b = height if i % 2 == 1 else height - 7
        pts_top.append(f"{x},{y_t}")
        pts_bot.insert(0, f"{x},{y_b}")
    poly = " ".join(pts_top + pts_bot)
    return f"""
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">
      <polygon points="{poly}" fill="#C84B28"/>
      <text x="{width // 2}" y="{height // 2 + 7}" text-anchor="middle" fill="#F2EDE4"
        font-family="'Space Mono', monospace" font-size="20" font-weight="700" letter-spacing="2.8">{label}</text>
    </svg>"""


def build_footer_lock_svg(ed_label: str, dark_mode: bool) -> str:
    handle_col = "#A89F91" if dark_mode else "#2A2826"
    pill = build_serrated_pill_svg(f"PORTE: LIVRE // {ed_label}", width=460, height=68)
    return f"""
    <div style="width:520px;height:150px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px;">
      {pill}
      <div style="font-family:'Space Mono',monospace;font-size:20px;letter-spacing:4px;color:{handle_col};">@SEMNUMERO.ED</div>
    </div>"""


def build_watermark_svg() -> str:
    return """
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 76" width="420" height="76">
      <rect x="4" y="10" width="68" height="56" rx="2" fill="#141312" fill-opacity="0.72" stroke="#F2EDE4" stroke-opacity="0.55" stroke-width="1.5"/>
      <text x="38" y="47" text-anchor="middle" fill="#F2EDE4" font-family="'Bricolage Grotesque', sans-serif" font-size="25" font-weight="800">S<tspan fill="#C84B28">/</tspan>N</text>
      <text x="90" y="45" fill="#F2EDE4" font-family="'Space Mono', monospace" font-size="17" letter-spacing="2.4">@SEMNUMERO.ED // SEM CEP</text>
    </svg>"""


def ease_out_cubic(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return 1.0 - (1.0 - t) ** 3


def ease_out_back(t: float, s: float = 1.6) -> float:
    t = max(0.0, min(1.0, t))
    return 1.0 + (s + 1.0) * (t - 1.0) ** 3 + s * (t - 1.0) ** 2


def lerp(a: float, b: float, t: float) -> float:
    return a + (b - a) * t


def paste_transformed(
    canvas: Image.Image,
    layer: Image.Image,
    cx: float,
    cy: float,
    scale: float = 1.0,
    angle: float = 0.0,
    opacity: float = 1.0,
) -> None:
    if opacity <= 0.005 or scale <= 0.005:
        return
    work = layer
    if opacity < 0.999:
        arr = np.array(work, dtype=np.float32)
        arr[..., 3] *= opacity
        work = Image.fromarray(np.round(arr).astype(np.uint8), mode="RGBA")
    if abs(scale - 1.0) > 1e-3:
        nw = max(1, int(round(work.width * scale)))
        nh = max(1, int(round(work.height * scale)))
        work = work.resize((nw, nh), Image.Resampling.BICUBIC)
    if abs(angle) > 1e-3:
        work = work.rotate(angle, resample=Image.Resampling.BICUBIC, expand=True)

    x0 = int(round(cx - work.width / 2))
    y0 = int(round(cy - work.height / 2))
    canvas.alpha_composite(work, dest=(x0, y0))


def synthesize_outro_wav(path: Path, duration: float = 2.4, sr: int = 48000) -> None:
    rng = np.random.default_rng(7)
    n = int(duration * sr)
    t = np.arange(n) / sr
    audio = np.zeros(n, dtype=np.float32)

    # 1) Soft paper slide at 0.25s
    t_p = t - 0.25
    mask_p = (t_p >= 0.0) & (t_p < 0.22)
    noise_p = rng.normal(0, 1, size=n).astype(np.float32)
    env_p = np.where(mask_p, np.sin(np.pi * np.clip(t_p / 0.22, 0, 1)) ** 1.6, 0.0)
    # simple smoothing for warm paper whoosh
    kernel = np.ones(18, dtype=np.float32) / 18.0
    warm_noise = np.convolve(noise_p, kernel, mode="same")
    audio += warm_noise * env_p * 0.14

    # 2) Crisp rubber stamp thump at 0.78s
    t_s = t - 0.78
    mask_s = (t_s >= 0.0) & (t_s < 0.25)
    ts_pos = np.maximum(t_s, 0.0)
    freq = 44.0 + 130.0 * np.exp(-ts_pos * 42.0)
    phase = 2.0 * math.pi * np.cumsum(freq) / sr
    thump = np.sin(phase) * np.exp(-ts_pos * 24.0) * 0.65
    click = rng.normal(0, 1, size=n).astype(np.float32) * np.exp(-ts_pos * 120.0) * 0.28
    audio += np.where(mask_s, thump + click, 0.0)

    # Soft limiter & stereo WAV
    audio = np.tanh(audio * 1.15) * 0.85
    pcm = np.round(np.column_stack([audio, audio]) * 32767.0).astype(np.int16)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm.tobytes())


def synthesize_intro_wav(path: Path, duration: float = 1.4, sr: int = 48000) -> None:
    rng = np.random.default_rng(17)
    n = int(duration * sr)
    t = np.arange(n) / sr
    audio = np.zeros(n, dtype=np.float32)

    # Dry mechanical click at 0.18s + tiny stamp tap at 0.28s
    for onset, f0, amp in ((0.18, 220.0, 0.26), (0.28, 130.0, 0.34)):
        ts = np.maximum(t - onset, 0.0)
        m = (t >= onset) & (t < onset + 0.12)
        body = np.sin(2 * math.pi * (f0 * np.exp(-ts * 25)) * ts) * np.exp(-ts * 45)
        snap = rng.normal(0, 1, size=n).astype(np.float32) * np.exp(-ts * 150) * 0.45
        audio += np.where(m, (body + snap) * amp, 0.0)

    audio = np.tanh(audio) * 0.8
    pcm = np.round(np.column_stack([audio, audio]) * 32767.0).astype(np.int16)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm.tobytes())


def make_grain_overlay(rng: np.random.Generator, base_rgb: tuple[int, int, int]) -> Image.Image:
    # Fast low-res grain upscaled slightly for organic 35mm texture
    small = rng.normal(0.0, 3.6, size=(HEIGHT // 2, WIDTH // 2, 1)).astype(np.float32)
    base = np.empty((HEIGHT // 2, WIDTH // 2, 3), dtype=np.float32)
    base[..., 0] = base_rgb[0]
    base[..., 1] = base_rgb[1]
    base[..., 2] = base_rgb[2]
    arr = np.clip(base + small, 0, 255).astype(np.uint8)
    img = Image.fromarray(arr, mode="RGB").resize((WIDTH, HEIGHT), Image.Resampling.BILINEAR)
    return img.convert("RGBA")


def encode_mp4(frames: list[Image.Image], wav_path: Path, out_mp4: Path) -> None:
    cmd = [
        "ffmpeg", "-y", "-loglevel", "error",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{WIDTH}x{HEIGHT}", "-r", str(FPS), "-i", "pipe:0",
        "-i", str(wav_path),
        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
        str(out_mp4),
    ]
    raw = b"".join(frame.convert("RGB").tobytes() for frame in frames)
    subprocess.run(cmd, input=raw, check=True)


def encode_webm_alpha(frames: list[Image.Image], wav_path: Path, out_webm: Path) -> None:
    cmd = [
        "ffmpeg", "-y", "-loglevel", "error",
        "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{WIDTH}x{HEIGHT}", "-r", str(FPS), "-i", "pipe:0",
        "-i", str(wav_path),
        "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-crf", "26", "-b:v", "0", "-deadline", "good", "-cpu-used", "4",
        "-c:a", "libopus", "-b:a", "128k", "-shortest",
        str(out_webm),
    ]
    raw = b"".join(frame.convert("RGBA").tobytes() for frame in frames)
    subprocess.run(cmd, input=raw, check=True)


def render_outro_frames(
    dark_mode: bool,
    stamp_base: Image.Image,
    slash: Image.Image,
    postmark: Image.Image,
    footer: Image.Image,
    ed_label: str,
) -> list[Image.Image]:
    rng = np.random.default_rng(101 if dark_mode else 202)
    base_col = CHARCOAL if dark_mode else PAPER
    total_frames = int(2.4 * FPS)
    frames: list[Image.Image] = []

    shake_offsets = {23: (-4, 3), 24: (4, -3), 25: (-2, 2), 26: (1, -1)}

    for idx in range(total_frames):
        t = idx / FPS
        canvas = make_grain_overlay(rng, base_col)

        sx, sy = shake_offsets.get(idx, (0, 0))
        cx, cy = WIDTH / 2 + sx, 850 + sy

        # 1) Stamp Base (0.20s -> 0.58s)
        if t >= 0.20:
            p = ease_out_cubic((t - 0.20) / 0.36)
            sc = lerp(1.14, 1.0, p)
            ang = lerp(4.0, 0.0, p)  # PIL rotates CCW
            op = min(1.0, (t - 0.20) / 0.14)
            paste_transformed(canvas, stamp_base, cx, cy, scale=sc, angle=ang, opacity=op)

        # 2) Terracotta Slash Wipe (0.38s -> 0.62s)
        if t >= 0.38:
            p_sl = ease_out_cubic((t - 0.38) / 0.24)
            p_card = ease_out_cubic((t - 0.20) / 0.36) if t >= 0.20 else 0.0
            sc = lerp(1.14, 1.0, p_card)
            ang = lerp(4.0, 0.0, p_card)
            slash_arr = np.array(slash, dtype=np.uint8)
            cut_y = int(round(slash.height * (1.0 - p_sl)))
            if cut_y > 0:
                slash_arr[:cut_y, :, 3] = 0
            paste_transformed(canvas, Image.fromarray(slash_arr, mode="RGBA"), cx, cy, scale=sc, angle=ang, opacity=1.0)

        # 3) Circular Postmark Slam (0.72s -> 0.90s)
        if t >= 0.72:
            p_pm = ease_out_back((t - 0.72) / 0.18, s=1.4)
            sc_pm = lerp(1.42, 0.84, min(1.12, p_pm))
            ang_pm = lerp(14.0, 0.0, min(1.0, (t - 0.72) / 0.18))
            op_pm = min(1.0, (t - 0.72) / 0.08)
            paste_transformed(canvas, postmark, cx + 265, cy - 175, scale=sc_pm, angle=ang_pm, opacity=op_pm)

        # 4) Footer Lockup (1.05s -> 1.40s)
        if t >= 1.05:
            p_ft = ease_out_cubic((t - 1.05) / 0.34)
            fy = lerp(1365, 1330, p_ft)
            paste_transformed(canvas, footer, WIDTH / 2 + sx, fy + sy, scale=1.0, angle=0.0, opacity=p_ft)

        frames.append(canvas)
    return frames


def render_intro_frames(
    intro_pill: Image.Image,
    intro_postmark: Image.Image,
    watermark: Image.Image,
) -> tuple[list[Image.Image], list[Image.Image]]:
    rng = np.random.default_rng(77)
    total_frames = int(1.4 * FPS)
    alpha_frames: list[Image.Image] = []
    demo_frames: list[Image.Image] = []

    for idx in range(total_frames):
        t = idx / FPS

        # Transparent overlay frame
        ov = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))

        # 0.14s -> 1.25s serrated pill slide-in top-left safe zone
        if 0.14 <= t <= 1.26:
            if t < 0.32:
                p = ease_out_cubic((t - 0.14) / 0.18)
                px = lerp(210, 290, p)
                op = p
            elif t > 1.08:
                p = (t - 1.08) / 0.18
                px = lerp(290, 250, p)
                op = 1.0 - p
            else:
                px, op = 290, 1.0
            paste_transformed(ov, intro_pill, px, 275, scale=1.0, angle=0.0, opacity=op)

        # 0.24s -> 1.26s circular postmark top-right safe zone
        if 0.24 <= t <= 1.26:
            if t < 0.42:
                p = ease_out_back((t - 0.24) / 0.18, s=1.2)
                sc = lerp(1.38, 0.85, min(1.05, p))
                op = min(1.0, (t - 0.24) / 0.08)
            elif t > 1.08:
                p = (t - 1.08) / 0.18
                sc = 0.85
                op = 1.0 - p
            else:
                sc, op = 0.85, 1.0
            paste_transformed(ov, intro_postmark, 835, 295, scale=sc, angle=0.0, opacity=op)

        # Subtle watermark at bottom right (within safe zone)
        paste_transformed(ov, watermark, 815, 1525, scale=0.82, angle=0.0, opacity=0.72)
        alpha_frames.append(ov)

        # Demo scene background (animated warm dark architectural doorway)
        bg = make_grain_overlay(rng, CHARCOAL)
        draw = ImageDraw.Draw(bg)
        drift = int(round(math.sin(t * 1.4) * 8))
        # Floor
        draw.rectangle([0, 1140 + drift, WIDTH, HEIGHT], fill=GRAPHITE + (255,))
        # Warm window/doorway
        draw.rectangle([280, 410 + drift, 800, 1140 + drift], fill=(54, 50, 46, 255), outline=TAUPE + (120,), width=3)
        draw.line([540, 410 + drift, 540, 1140 + drift], fill=CHARCOAL + (255,), width=14)
        draw.line([280, 775 + drift, 800, 775 + drift], fill=CHARCOAL + (255,), width=14)
        # Terracotta practical sign
        draw.rectangle([425, 920 + drift, 655, 995 + drift], fill=TERRACOTTA + (235,))
        bg.alpha_composite(ov)
        demo_frames.append(bg)

    return alpha_frames, demo_frames


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--ed", default="ED. 01", help='Código da edição (ex.: "ED. 01")')
    parser.add_argument(
        "--out",
        default=None,
        help="Pasta de saída. Padrão: edicoes/ed-XX-<slug>/motion/ (ou edicoes/ed-XX/motion/ se a pasta da edição ainda não existir).",
    )
    parser.add_argument(
        "--oficial",
        action="store_true",
        help="Grava em assets/motion/ e substitui as vinhetas oficiais exibidas no hub.",
    )
    args = parser.parse_args()

    ed_label = args.ed.strip().upper()
    ed_compact = ed_label.replace(" ", "")
    # Texto entra dentro de SVG/HTML: escapa &, < e > para não quebrar a renderização.
    ed_label_svg = html.escape(ed_label, quote=True)
    ed_compact_svg = html.escape(ed_compact, quote=True)

    if shutil.which("ffmpeg") is None:
        raise SystemExit("[S/N] ffmpeg não encontrado no PATH. Instale o ffmpeg (com libx264, libvpx-vp9 e libopus) e tente de novo.")

    repo_root = Path(__file__).resolve().parent.parent
    if args.out and args.oficial:
        raise SystemExit("[S/N] Use --out ou --oficial, não os dois.")
    if args.oficial:
        motion_dir = repo_root / "assets" / "motion"
    elif args.out:
        motion_dir = Path(args.out).expanduser().resolve()
    else:
        digits = "".join(ch for ch in ed_label if ch.isdigit()) or "XX"
        ed_slug = f"ed-{int(digits):02d}" if digits.isdigit() else "ed-XX"
        matches = sorted((repo_root / "edicoes").glob(f"{ed_slug}-*"))
        ed_dir = matches[0] if matches else repo_root / "edicoes" / ed_slug
        motion_dir = ed_dir / "motion"
    overlays_dir = motion_dir / "overlays"
    overlays_dir.mkdir(parents=True, exist_ok=True)

    chrome_exe = find_chrome()
    print(f"[S/N] Usando Chrome: {chrome_exe} | Edicao: {ed_label} | Saída: {motion_dir}")

    with tempfile.TemporaryDirectory(prefix="sn_vinheta_") as tmp_str:
        tmp_dir = Path(tmp_str)

        # 1. Rasterize all layers via Chrome headless difference matting
        stamp_dark = render_html_rgba(chrome_exe, tmp_dir, "stamp_dark", build_stamp_base_svg(True), 860, 560)
        stamp_paper = render_html_rgba(chrome_exe, tmp_dir, "stamp_paper", build_stamp_base_svg(False), 860, 560)
        slash = render_html_rgba(chrome_exe, tmp_dir, "slash", build_slash_svg(), 860, 560)
        postmark_dark = render_html_rgba(chrome_exe, tmp_dir, "pm_dark", build_postmark_svg(ed_compact_svg, "#F2EDE4"), 420, 220)
        postmark_paper = render_html_rgba(chrome_exe, tmp_dir, "pm_paper", build_postmark_svg(ed_compact_svg, "#141312"), 420, 220)
        postmark_intro = render_html_rgba(chrome_exe, tmp_dir, "pm_intro", build_postmark_svg(ed_compact_svg, "#F2EDE4", "rgba(20,19,18,0.4)"), 420, 220)
        footer_dark = render_html_rgba(chrome_exe, tmp_dir, "ft_dark", build_footer_lock_svg(ed_label_svg, True), 520, 150)
        footer_paper = render_html_rgba(chrome_exe, tmp_dir, "ft_paper", build_footer_lock_svg(ed_label_svg, False), 520, 150)
        intro_pill = render_html_rgba(chrome_exe, tmp_dir, "intro_pill", build_serrated_pill_svg(f"REMESSA // {ed_label_svg}", 440, 72), 440, 72)
        watermark = render_html_rgba(chrome_exe, tmp_dir, "watermark", build_watermark_svg(), 420, 76)

        # 2. Save reusable transparent PNG overlays for CapCut / Edits / Canva
        full_stamp_dark = stamp_dark.copy()
        full_stamp_dark.alpha_composite(slash)
        full_stamp_dark.alpha_composite(postmark_dark.resize((276, 145), Image.Resampling.LANCZOS), dest=(542, 92))
        full_stamp_dark.save(overlays_dir / "selo-postal-dark.png")

        full_stamp_paper = stamp_paper.copy()
        full_stamp_paper.alpha_composite(slash)
        full_stamp_paper.alpha_composite(postmark_paper.resize((276, 145), Image.Resampling.LANCZOS), dest=(542, 92))
        full_stamp_paper.save(overlays_dir / "selo-postal-paper.png")

        postmark_intro.save(overlays_dir / "carimbo-ondulado.png")
        intro_pill.save(overlays_dir / "etiqueta-serrilhada.png")
        watermark.save(overlays_dir / "marca-dagua-sn.png")

        # 3. Synthesize mechanical stamp SFX WAVs
        outro_wav = tmp_dir / "outro_sfx.wav"
        intro_wav = tmp_dir / "intro_sfx.wav"
        synthesize_outro_wav(outro_wav)
        synthesize_intro_wav(intro_wav)

        # 4. Render Outro MP4s (Carvão & Papel)
        print("[S/N] Renderizando vinheta-outro-carvao-1080x1920.mp4...")
        outro_dark_frames = render_outro_frames(True, stamp_dark, slash, postmark_dark, footer_dark, ed_label)
        encode_mp4(outro_dark_frames, outro_wav, motion_dir / "vinheta-outro-carvao-1080x1920.mp4")

        print("[S/N] Renderizando vinheta-outro-papel-1080x1920.mp4...")
        outro_paper_frames = render_outro_frames(False, stamp_paper, slash, postmark_paper, footer_paper, ed_label)
        encode_mp4(outro_paper_frames, outro_wav, motion_dir / "vinheta-outro-papel-1080x1920.mp4")

        # 5. Render Intro (Alpha WebM + Demo MP4)
        print("[S/N] Renderizando intro-micro-carimbo-alpha.webm e intro-micro-carimbo-demo.mp4...")
        alpha_frames, demo_frames = render_intro_frames(intro_pill, postmark_intro, watermark)
        encode_webm_alpha(alpha_frames, intro_wav, motion_dir / "intro-micro-carimbo-alpha.webm")
        encode_mp4(demo_frames, intro_wav, motion_dir / "intro-micro-carimbo-demo.mp4")

    print(f"[S/N] Concluído com sucesso em {motion_dir}")


if __name__ == "__main__":
    main()
