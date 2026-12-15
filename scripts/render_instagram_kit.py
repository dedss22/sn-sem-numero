#!/usr/bin/env python3
"""
Gerador oficial do Kit de Perfil do Instagram da S/N (Sem Número) — Direção 07.

Gera em assets/instagram/:
  - avatar-01-carvao-1080x1080.png
  - avatar-02-papel-1080x1080.png
  - avatar-03-carimbo-editorial-1080x1080.png
  - destaque-01-edicoes.png (1080x1920)
  - destaque-02-manifesto.png (1080x1920)
  - destaque-03-bastidores.png (1080x1920)
  - destaque-04-arquivo.png (1080x1920)

Uso:
  python -u scripts/render_instagram_kit.py
"""

from __future__ import annotations

import shutil
import subprocess
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image

GOOGLE_FONTS_LINK = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
    '<link href="https://fonts.googleapis.com/css2?'
    'family=Bricolage+Grotesque:opsz,wght@12..96,400;12..96,700;12..96,800&'
    'family=Instrument+Serif:ital@0;1&'
    'family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">'
)

SN_MONOGRAM_PATHS = """
  <path d="M26 50 C26 24, 54 14, 80 14 C104 14, 122 26, 124 46 L94 46 C92 37, 84 34, 75 34 C62 34, 56 40, 56 48 C56 59, 70 62, 92 67 C118 73, 132 86, 132 108 C132 135, 108 148, 76 148 C46 148, 22 133, 20 107 L52 107 C54 120, 65 126, 77 126 C91 126, 99 120, 99 110 C99 99, 86 95, 65 90 C39 84, 26 72, 26 50 Z" fill="{ink}"/>
  <polygon points="184,4 214,4 146,162 116,162" fill="#C84B28"/>
  <path d="M198 146 L198 16 L232 16 L278 97 L278 16 L308 16 L308 146 L274 146 L228 65 L228 146 Z" fill="{ink}"/>
  <circle cx="326" cy="24" r="6" fill="#C84B28"/>
"""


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
    raise FileNotFoundError("Chrome/Edge nao encontrado.")


def render_svg_png(
    chrome_exe: str,
    tmp_dir: Path,
    name: str,
    svg_markup: str,
    bg_hex: str,
    width: int,
    height: int,
    out_path: Path,
    seed: int,
) -> None:
    html_file = tmp_dir / f"{name}.html"
    raw_png = tmp_dir / f"{name}_2x.png"
    profile_dir = tmp_dir / f"prof_{name}"
    profile_dir.mkdir(parents=True, exist_ok=True)

    html = f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="UTF-8">{GOOGLE_FONTS_LINK}
<style>
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{
  width: {width}px; height: {height}px; overflow: hidden;
  background: {bg_hex};
  -webkit-font-smoothing: antialiased;
}}
</style></head><body>{svg_markup}</body></html>"""
    html_file.write_text(html, encoding="utf-8")

    cmd = [
        chrome_exe,
        "--headless=new",
        "--disable-gpu",
        "--hide-scrollbars",
        "--force-device-scale-factor=2",
        f"--user-data-dir={profile_dir}",
        f"--screenshot={raw_png}",
        f"--window-size={width},{height}",
        "--virtual-time-budget=4500",
        html_file.resolve().as_uri(),
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    im = Image.open(raw_png).convert("RGB").resize((width, height), Image.Resampling.LANCZOS)
    arr = np.asarray(im, dtype=np.float32)

    # Subtle 35mm organic grain matching Direction 07
    rng = np.random.default_rng(seed)
    grain = rng.normal(0.0, 2.2, size=(height, width, 1)).astype(np.float32)
    arr = np.clip(arr + grain, 0.0, 255.0).astype(np.uint8)
    Image.fromarray(arr, mode="RGB").save(out_path, format="PNG", optimize=True)


def avatar_monogram_svg(dark: bool) -> str:
    bg = "#141312" if dark else "#F2EDE4"
    ink = "#F2EDE4" if dark else "#141312"
    outer_ring = "#A89F91" if dark else "#141312"
    outer_op = "0.28" if dark else "0.22"
    # Monogram scaled 2.05x, optically centered at (540, 540)
    # Core bounding box center ~ (164, 83) -> tx = 540 - 164*2.05 - 4 = 200, ty = 540 - 83*2.05 = 370
    mono = SN_MONOGRAM_PATHS.format(ink=ink)
    return f"""
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1080" width="1080" height="1080" fill="none">
      <rect width="1080" height="1080" fill="{bg}"/>
      <circle cx="540" cy="540" r="468" stroke="{outer_ring}" stroke-opacity="{outer_op}" stroke-width="2.5"/>
      <circle cx="540" cy="540" r="436" stroke="#C84B28" stroke-opacity="0.72" stroke-width="2.5" stroke-dasharray="12 14"/>
      <g transform="translate(200, 370) scale(2.05)">
        {mono}
      </g>
    </svg>"""


def avatar_carimbo_svg() -> str:
    # Postal stamp circular lockup safely inside r <= 390px (Instagram mask + Stories ring safe)
    return """
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1080" width="1080" height="1080" fill="none">
      <rect width="1080" height="1080" fill="#141312"/>
      <!-- Wavy subtle cancellation lines crossing right -->
      <g stroke="#C84B28" stroke-opacity="0.32" stroke-width="4" fill="none">
        <path d="M560 340 Q620 310 680 340 T800 340 T920 340"/>
        <path d="M560 374 Q620 344 680 374 T800 374 T920 374"/>
        <path d="M560 408 Q620 378 680 408 T800 408 T920 408"/>
      </g>
      <g transform="translate(540, 540) rotate(-7)">
        <circle cx="0" cy="0" r="416" stroke="#C84B28" stroke-width="7"/>
        <circle cx="0" cy="0" r="384" stroke="#C84B28" stroke-width="2.5" stroke-dasharray="10 12"/>
        <text x="0" y="-142" text-anchor="middle" fill="#C84B28" font-family="'Space Mono', monospace" font-size="38" font-weight="700" letter-spacing="10">ENDEREÇO</text>
        <text x="0" y="54" text-anchor="middle" fill="#F2EDE4" font-family="'Bricolage Grotesque', sans-serif" font-size="228" font-weight="800" letter-spacing="-8">S<tspan fill="#C84B28">/</tspan>N</text>
        <text x="0" y="168" text-anchor="middle" fill="#A89F91" font-family="'Space Mono', monospace" font-size="32" font-weight="700" letter-spacing="8">SEM CEP</text>
      </g>
    </svg>"""


def highlight_cover_svg(kind: str) -> str:
    # 1080x1920 with emblem centered at (540, 960) inside r=300px safe circle
    if kind == "edicoes":
        return """
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920" width="1080" height="1920" fill="none">
          <rect width="1080" height="1920" fill="#141312"/>
          <circle cx="540" cy="960" r="290" stroke="#C84B28" stroke-width="3" stroke-dasharray="10 12"/>
          <circle cx="540" cy="960" r="264" stroke="#A89F91" stroke-opacity="0.3" stroke-width="1.5"/>
          <text x="540" y="1008" text-anchor="middle" fill="#F2EDE4" font-family="'Bricolage Grotesque', sans-serif" font-size="148" font-weight="800" letter-spacing="-4">ED<tspan fill="#C84B28">.</tspan></text>
          <text x="540" y="1090" text-anchor="middle" fill="#A89F91" font-family="'Space Mono', monospace" font-size="26" letter-spacing="7">SÉRIE</text>
        </svg>"""
    if kind == "manifesto":
        mono = SN_MONOGRAM_PATHS.format(ink="#141312")
        return f"""
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920" width="1080" height="1920" fill="none">
          <rect width="1080" height="1920" fill="#F2EDE4"/>
          <circle cx="540" cy="960" r="290" stroke="#141312" stroke-opacity="0.28" stroke-width="2"/>
          <circle cx="540" cy="960" r="264" stroke="#C84B28" stroke-opacity="0.8" stroke-width="2.5" stroke-dasharray="8 10"/>
          <g transform="translate(336, 858) scale(1.24)">
            {mono}
          </g>
        </svg>"""
    if kind == "bastidores":
        return """
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920" width="1080" height="1920" fill="none">
          <rect width="1080" height="1920" fill="#141312"/>
          <rect x="330" y="790" width="420" height="340" stroke="#A89F91" stroke-opacity="0.45" stroke-width="2"/>
          <path d="M330 840 V790 H380 M700 790 H750 V840 M330 1080 V1130 H380 M700 1130 H750 V1080" stroke="#F2EDE4" stroke-width="5"/>
          <circle cx="705" cy="835" r="14" fill="#C84B28"/>
          <text x="540" y="982" text-anchor="middle" fill="#F2EDE4" font-family="'Space Mono', monospace" font-size="78" font-weight="700" letter-spacing="6">35MM</text>
          <text x="540" y="1046" text-anchor="middle" fill="#A89F91" font-family="'Space Mono', monospace" font-size="24" letter-spacing="6">CENA &amp; COR</text>
        </svg>"""
    return """
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920" width="1080" height="1920" fill="none">
      <rect width="1080" height="1920" fill="#141312"/>
      <g transform="translate(540, 960) rotate(-9)">
        <circle cx="0" cy="0" r="286" stroke="#C84B28" stroke-width="5"/>
        <circle cx="0" cy="0" r="254" stroke="#C84B28" stroke-width="2" stroke-dasharray="8 10"/>
        <text x="0" y="-56" text-anchor="middle" fill="#C84B28" font-family="'Space Mono', monospace" font-size="28" font-weight="700" letter-spacing="8">ENDEREÇO</text>
        <text x="0" y="34" text-anchor="middle" fill="#F2EDE4" font-family="'Instrument Serif', Georgia, serif" font-style="italic" font-size="94">Sem CEP</text>
        <text x="0" y="102" text-anchor="middle" fill="#A89F91" font-family="'Space Mono', monospace" font-size="24" letter-spacing="6">ARQUIVO S/N</text>
      </g>
    </svg>"""


def main() -> None:
    repo_root = Path(__file__).resolve().parent.parent
    out_dir = repo_root / "assets" / "instagram"
    out_dir.mkdir(parents=True, exist_ok=True)
    chrome_exe = find_chrome()
    print(f"[S/N IG] Usando Chrome: {chrome_exe}")

    with tempfile.TemporaryDirectory(prefix="sn_ig_") as tmp_str:
        tmp_dir = Path(tmp_str)

        print("[S/N IG] Gerando 3 avatares 1080x1080...")
        render_svg_png(chrome_exe, tmp_dir, "av_carvao", avatar_monogram_svg(True), "#141312", 1080, 1080, out_dir / "avatar-01-carvao-1080x1080.png", 11)
        render_svg_png(chrome_exe, tmp_dir, "av_papel", avatar_monogram_svg(False), "#F2EDE4", 1080, 1080, out_dir / "avatar-02-papel-1080x1080.png", 12)
        render_svg_png(chrome_exe, tmp_dir, "av_carimbo", avatar_carimbo_svg(), "#141312", 1080, 1080, out_dir / "avatar-03-carimbo-editorial-1080x1080.png", 13)

        print("[S/N IG] Gerando 4 capas de Destaques 1080x1920...")
        render_svg_png(chrome_exe, tmp_dir, "hl_ed", highlight_cover_svg("edicoes"), "#141312", 1080, 1920, out_dir / "destaque-01-edicoes.png", 21)
        render_svg_png(chrome_exe, tmp_dir, "hl_man", highlight_cover_svg("manifesto"), "#F2EDE4", 1080, 1920, out_dir / "destaque-02-manifesto.png", 22)
        render_svg_png(chrome_exe, tmp_dir, "hl_bas", highlight_cover_svg("bastidores"), "#141312", 1080, 1920, out_dir / "destaque-03-bastidores.png", 23)
        render_svg_png(chrome_exe, tmp_dir, "hl_arq", highlight_cover_svg("arquivo"), "#141312", 1080, 1920, out_dir / "destaque-04-arquivo.png", 24)

    print("[S/N IG] Kit do Instagram salvo com sucesso em assets/instagram/!")


if __name__ == "__main__":
    main()
