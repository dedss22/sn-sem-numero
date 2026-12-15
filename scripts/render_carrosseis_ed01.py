#!/usr/bin/env python3
"""
Renderizador oficial dos 2 carrosséis da ED. 01 — S/N (Sem Número)
Combina Interface Digital S/N (Direção 07) com pinturas e desenhos em 1080x1350 PNG.

Saídas:
  - edicoes/ed-01-sem-endereco/exports/carrossel-arte/01.png ... 06.png
  - edicoes/ed-01-sem-endereco/exports/carrossel-editorial/01.png ... 07.png
"""

from __future__ import annotations

import base64
import shutil
import subprocess
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image

W, H = 1080, 1350

GOOGLE_FONTS = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
    '<link href="https://fonts.googleapis.com/css2?'
    'family=Bricolage+Grotesque:opsz,wght@12..96,400;12..96,500;12..96,700;12..96,800&'
    'family=Instrument+Serif:ital@0;1&'
    'family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">'
)

COMMON_CSS = """
:root {
  --paper: #F2EDE4;
  --charcoal: #141312;
  --graphite: #2A2826;
  --taupe: #A89F91;
  --terracotta: #C84B28;
  --f-disp: 'Bricolage Grotesque', sans-serif;
  --f-serif: 'Instrument Serif', serif;
  --f-mono: 'Space Mono', monospace;
}
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body {
  width: 1080px;
  height: 1350px;
  overflow: hidden;
  font-family: var(--f-disp);
  -webkit-font-smoothing: antialiased;
}
.serif-it {
  font-family: var(--f-serif);
  font-style: italic;
  font-weight: 400;
  color: var(--terracotta);
  font-size: 1.08em;
}
.pill {
  display: inline-flex;
  align-items: center;
  font-family: var(--f-mono);
  font-size: 18px;
  font-weight: 700;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  padding: 10px 22px;
  background: var(--terracotta);
  color: var(--paper);
  clip-path: polygon(
    0% 14%, 4% 0%, 8% 14%, 12% 0%, 16% 14%, 20% 0%, 24% 14%, 28% 0%, 32% 14%, 36% 0%, 40% 14%, 44% 0%, 48% 14%, 52% 0%, 56% 14%, 60% 0%, 64% 14%, 68% 0%, 72% 14%, 76% 0%, 80% 14%, 84% 0%, 88% 14%, 92% 0%, 96% 14%, 100% 0%,
    100% 86%, 96% 100%, 92% 86%, 88% 100%, 84% 86%, 80% 100%, 76% 86%, 72% 100%, 68% 86%, 64% 100%, 60% 86%, 56% 100%, 52% 86%, 48% 100%, 44% 86%, 40% 100%, 36% 86%, 32% 100%, 28% 86%, 24% 100%, 20% 86%, 16% 100%, 12% 86%, 8% 100%, 4% 86%, 0% 100%
  );
}
.pill.dark { background: var(--charcoal); color: var(--paper); }
.stamp-perf {
  padding: 20px;
  background-color: var(--charcoal);
  background-image:
    radial-gradient(circle at 12px 0, var(--paper) 6px, transparent 6.5px),
    radial-gradient(circle at 12px 100%, var(--paper) 6px, transparent 6.5px),
    radial-gradient(circle at 0 12px, var(--paper) 6px, transparent 6.5px),
    radial-gradient(circle at 100% 12px, var(--paper) 6px, transparent 6.5px);
  background-size: 24px 100%, 24px 100%, 100% 24px, 100% 24px;
  background-repeat: repeat-x, repeat-x, repeat-y, repeat-y;
}
"""

POSTMARK_DARK_SVG = """
<svg viewBox="0 0 260 130" width="250" height="125" fill="none">
  <g stroke="#C84B28" stroke-width="2.5" fill="none" opacity="0.92">
    <path d="M108 38 Q128 26 148 38 T188 38 T228 38 T254 38"/>
    <path d="M108 54 Q128 42 148 54 T188 54 T228 54 T254 54"/>
    <path d="M108 70 Q128 58 148 70 T188 70 T228 70 T254 70"/>
    <path d="M108 86 Q128 74 148 86 T188 86 T228 86 T254 86"/>
  </g>
  <g transform="translate(68, 65) rotate(-11)">
    <circle cx="0" cy="0" r="52" stroke="#C84B28" stroke-width="2.6" fill="rgba(20,19,18,0.42)"/>
    <circle cx="0" cy="0" r="43" stroke="#C84B28" stroke-width="1.2" stroke-dasharray="3 4" fill="none"/>
    <text x="0" y="-14" text-anchor="middle" fill="#C84B28" font-family="'Space Mono', monospace" font-size="9" font-weight="700" letter-spacing="1.6">ENDEREÇO</text>
    <text x="0" y="9" text-anchor="middle" fill="#F2EDE4" font-family="'Bricolage Grotesque', sans-serif" font-size="22" font-weight="800">S/N</text>
    <text x="0" y="25" text-anchor="middle" fill="#C84B28" font-family="'Space Mono', monospace" font-size="8" letter-spacing="1.1">SEM CEP • ED.01</text>
  </g>
</svg>"""

POSTMARK_PAPER_SVG = """
<svg viewBox="0 0 260 130" width="240" height="120" fill="none">
  <g stroke="#C84B28" stroke-width="2.5" fill="none" opacity="0.92">
    <path d="M108 38 Q128 26 148 38 T188 38 T228 38 T254 38"/>
    <path d="M108 54 Q128 42 148 54 T188 54 T228 54 T254 54"/>
    <path d="M108 70 Q128 58 148 70 T188 70 T228 70 T254 70"/>
    <path d="M108 86 Q128 74 148 86 T188 86 T228 86 T254 86"/>
  </g>
  <g transform="translate(68, 65) rotate(-11)">
    <circle cx="0" cy="0" r="52" stroke="#C84B28" stroke-width="2.6" fill="rgba(242,237,228,0.82)"/>
    <circle cx="0" cy="0" r="43" stroke="#C84B28" stroke-width="1.2" stroke-dasharray="3 4" fill="none"/>
    <text x="0" y="-14" text-anchor="middle" fill="#C84B28" font-family="'Space Mono', monospace" font-size="9" font-weight="700" letter-spacing="1.6">ENDEREÇO</text>
    <text x="0" y="9" text-anchor="middle" fill="#141312" font-family="'Bricolage Grotesque', sans-serif" font-size="22" font-weight="800">S/N</text>
    <text x="0" y="25" text-anchor="middle" fill="#C84B28" font-family="'Space Mono', monospace" font-size="8" letter-spacing="1.1">SEM CEP • ED.01</text>
  </g>
</svg>"""


def find_chrome() -> str:
    candidates = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        shutil.which("google-chrome") or "",
        shutil.which("chrome") or "",
    ]
    for p in candidates:
        if p and Path(p).exists():
            return str(p)
    raise FileNotFoundError("Chrome/Edge nao encontrado.")


def img_data_uri(path: Path) -> str:
    ext = path.suffix.lower().lstrip(".")
    mime = "image/jpeg" if ext in ("jpg", "jpeg") else "image/png"
    b64 = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{b64}"


def render_slide(chrome: str, tmp: Path, name: str, body_html: str, out_png: Path, seed: int) -> None:
    html_file = tmp / f"{name}.html"
    raw_png = tmp / f"{name}_2x.png"
    prof = tmp / f"prof_{name}"
    prof.mkdir(parents=True, exist_ok=True)

    doc = f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="UTF-8">{GOOGLE_FONTS}
    <style>{COMMON_CSS}</style></head><body>{body_html}</body></html>"""
    html_file.write_text(doc, encoding="utf-8")

    cmd = [
        chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars",
        "--force-device-scale-factor=2",
        f"--user-data-dir={prof}",
        f"--screenshot={raw_png}",
        f"--window-size={W},{H}",
        "--virtual-time-budget=4500",
        html_file.resolve().as_uri(),
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    im = Image.open(raw_png).convert("RGB").resize((W, H), Image.Resampling.LANCZOS)
    arr = np.asarray(im, dtype=np.float32)
    rng = np.random.default_rng(seed)
    grain = rng.normal(0.0, 2.0, size=(H, W, 1)).astype(np.float32)
    arr = np.clip(arr + grain, 0.0, 255.0).astype(np.uint8)
    Image.fromarray(arr, mode="RGB").save(out_png, format="PNG", optimize=True)


def build_art_slides(artes_dir: Path) -> list[tuple[str, str]]:
    i01 = img_data_uri(artes_dir / "arte-01-mesa-capa.png")
    i02 = img_data_uri(artes_dir / "arte-02-chave-orfa.png")
    i03 = img_data_uri(artes_dir / "arte-03-banco-17h40.png")
    i04 = img_data_uri(artes_dir / "arte-04-rascunho-nanquim.png")
    i05 = img_data_uri(artes_dir / "arte-05-corredor-3h.png")

    s1 = f"""
    <div style="width:1080px;height:1350px;position:relative;background:var(--charcoal);">
      <img src="{i01}" style="width:100%;height:100%;object-fit:cover;display:block;filter:contrast(1.04) saturate(0.92);" />
      <div style="position:absolute;inset:0;background:linear-gradient(180deg, rgba(20,19,18,0.68) 0%, rgba(20,19,18,0) 24%, rgba(20,19,18,0.08) 54%, rgba(20,19,18,0.92) 100%);"></div>

      <!-- Interface Top HUD -->
      <div style="position:absolute;top:56px;left:64px;right:64px;display:flex;justify-content:space-between;align-items:flex-start;">
        <div>
          <span class="pill">ED. 01 // PRANCHA</span>
          <div style="font-family:var(--f-mono);font-size:15px;color:var(--paper);opacity:0.8;margin-top:12px;letter-spacing:0.08em;">CATÁLOGO ILUSTRADO • REF S/N-01</div>
        </div>
        <div style="margin-right:-24px;margin-top:-12px;">{POSTMARK_DARK_SVG}</div>
      </div>

      <!-- Headline Bottom -->
      <div style="position:absolute;bottom:64px;left:64px;right:64px;color:var(--paper);">
        <h1 style="font-size:108px;font-weight:800;line-height:0.94;letter-spacing:-0.03em;margin-bottom:22px;">
          Objetos sem <span class="serif-it">endereço</span>
        </h1>
        <p style="font-size:32px;line-height:1.3;color:var(--paper);opacity:0.92;max-width:740px;margin-bottom:36px;">
          Pequenas cenas e peças do cotidiano que ninguém sabe exatamente onde guardar.
        </p>
        <div style="display:flex;justify-content:space-between;align-items:center;border-top:1px solid rgba(168,159,145,0.45);padding-top:20px;font-family:var(--f-mono);font-size:18px;color:var(--taupe);letter-spacing:0.08em;">
          <span>@SEMNUMERO.ED</span>
          <span>ARRASTE PARA ABRIR · 01 / 06 →</span>
        </div>
      </div>
    </div>"""

    s2 = f"""
    <div style="width:1080px;height:1350px;background:var(--paper);padding:64px;display:flex;flex-direction:column;justify-content:space-between;position:relative;">
      <!-- Top Bar UI -->
      <div style="display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid var(--taupe);padding-bottom:18px;font-family:var(--f-mono);font-size:17px;color:var(--graphite);letter-spacing:0.08em;">
        <span><strong style="color:var(--terracotta);">ITEM 01</strong> // ARQUIVO FÍSICO</span>
        <span>ED. 01 · PRANCHA</span>
      </div>

      <!-- Digital Window Framing Painting -->
      <div style="border:1.5px solid var(--charcoal);background:#EAE3D6;position:relative;">
        <div style="display:flex;justify-content:space-between;align-items:center;padding:14px 20px;border-bottom:1px solid var(--charcoal);background:var(--paper);font-family:var(--f-mono);font-size:15px;color:var(--charcoal);">
          <span style="display:flex;gap:8px;align-items:center;">
            <span style="width:10px;height:10px;border-radius:50%;background:var(--terracotta);display:inline-block;"></span>
            <span style="width:10px;height:10px;border-radius:50%;border:1px solid var(--charcoal);display:inline-block;"></span>
            <span style="margin-left:8px;">OBJETO_01.RAW</span>
          </span>
          <span style="color:var(--graphite);">GUACHE / PAPEL ALGODÃO</span>
        </div>
        <img src="{i02}" style="width:100%;height:610px;object-fit:cover;display:block;" />
        <div style="position:absolute;bottom:-58px;right:-26px;">{POSTMARK_PAPER_SVG}</div>
      </div>

      <!-- Caption Block -->
      <div style="padding-top:10px;">
        <h2 style="font-size:66px;font-weight:800;line-height:0.98;letter-spacing:-0.03em;color:var(--charcoal);margin-bottom:16px;">
          A chave <span class="serif-it">órfã.</span>
        </h2>
        <p style="font-size:30px;line-height:1.38;color:var(--graphite);max-width:860px;">
          Ninguém lembra qual porta ela abria — mas jogar fora parece um pequeno crime contra a memória.
        </p>
      </div>

      <div style="display:flex;justify-content:space-between;align-items:center;border-top:1px solid var(--taupe);padding-top:18px;font-family:var(--f-mono);font-size:16px;color:var(--graphite);letter-spacing:0.06em;">
        <span>FUNÇÃO: PORTAS DEMOLIDAS • CEP: S/N</span>
        <span>02 / 06</span>
      </div>
    </div>"""

    s3 = f"""
    <div style="width:1080px;height:1350px;background:var(--charcoal);padding:42px;display:flex;flex-direction:column;position:relative;">
      <div style="flex:1;position:relative;border:1px solid rgba(168,159,145,0.5);overflow:hidden;">
        <img src="{i03}" style="width:100%;height:100%;object-fit:cover;display:block;" />
        <div style="position:absolute;inset:0;background:linear-gradient(180deg, rgba(20,19,18,0.62) 0%, rgba(20,19,18,0) 24%, rgba(20,19,18,0.08) 56%, rgba(20,19,18,0.94) 100%);"></div>

        <div style="position:absolute;top:36px;left:40px;right:40px;display:flex;justify-content:space-between;align-items:center;font-family:var(--f-mono);font-size:16px;color:var(--paper);">
          <span class="pill">ITEM 02 // 17H40</span>
          <span style="background:rgba(20,19,18,0.75);padding:8px 14px;border:1px solid rgba(168,159,145,0.45);">ÓLEO SOBRE TELA</span>
        </div>

        <div style="position:absolute;bottom:40px;left:40px;right:40px;color:var(--paper);">
          <h2 style="font-size:78px;font-weight:800;line-height:0.96;letter-spacing:-0.03em;margin-bottom:16px;">
            O banco das <span class="serif-it">17h40.</span>
          </h2>
          <p style="font-size:30px;line-height:1.36;color:var(--paper);opacity:0.92;max-width:820px;margin-bottom:26px;">
            Reservado para quem precisava de dez minutos antes de voltar pra própria rotina.
          </p>
          <div style="display:flex;justify-content:space-between;border-top:1px solid rgba(168,159,145,0.45);padding-top:16px;font-family:var(--f-mono);font-size:16px;color:var(--taupe);">
            <span>@SEMNUMERO.ED</span>
            <span>03 / 06</span>
          </div>
        </div>
      </div>
    </div>"""

    s4 = f"""
    <div style="width:1080px;height:1350px;background:var(--paper);padding:64px;display:flex;flex-direction:column;justify-content:space-between;">
      <div style="display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid var(--taupe);padding-bottom:18px;font-family:var(--f-mono);font-size:17px;color:var(--graphite);letter-spacing:0.08em;">
        <span><strong style="color:var(--terracotta);">ITEM 03</strong> // RASCUNHO</span>
        <span>NANQUIM &amp; CARVÃO</span>
      </div>

      <div class="stamp-perf" style="position:relative;">
        <div style="border:1px solid rgba(168,159,145,0.45);padding:12px;background:var(--charcoal);">
          <img src="{i04}" style="width:100%;height:590px;object-fit:cover;display:block;" />
        </div>
        <div style="position:absolute;top:-34px;right:-16px;">{POSTMARK_PAPER_SVG}</div>
      </div>

      <div>
        <h2 style="font-size:62px;font-weight:800;line-height:0.98;letter-spacing:-0.03em;color:var(--charcoal);margin-bottom:14px;">
          A carta <span class="serif-it">quase</span> enviada.
        </h2>
        <p style="font-size:29px;line-height:1.38;color:var(--graphite);max-width:860px;">
          Dobradas três vezes, relidas à meia-noite e guardadas no bolso até o papel perder o vinco.
        </p>
      </div>

      <div style="display:flex;justify-content:space-between;border-top:1px solid var(--taupe);padding-top:18px;font-family:var(--f-mono);font-size:16px;color:var(--graphite);">
        <span>STATUS: QUASE ENVIADO • PORTE: S/N</span>
        <span>04 / 06</span>
      </div>
    </div>"""

    s5 = f"""
    <div style="width:1080px;height:1350px;background:var(--charcoal);padding:64px;display:flex;flex-direction:column;justify-content:space-between;color:var(--paper);">
      <div style="display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid rgba(168,159,145,0.35);padding-bottom:18px;font-family:var(--f-mono);font-size:17px;color:var(--taupe);letter-spacing:0.08em;">
        <span><strong style="color:var(--terracotta);">ITEM 04</strong> // 03:00 AM</span>
        <span>ÓLEO ATMOSFÉRICO</span>
      </div>

      <div style="border:1px solid rgba(168,159,145,0.5);background:var(--graphite);position:relative;">
        <div style="display:flex;justify-content:space-between;padding:12px 18px;border-bottom:1px solid rgba(168,159,145,0.35);font-family:var(--f-mono);font-size:14px;color:var(--taupe);">
          <span>CORREDOR_3AM.OIL</span>
          <span>LUZ TERRACOTA // PORTA ENTREABERTA</span>
        </div>
        <img src="{i05}" style="width:100%;height:600px;object-fit:cover;display:block;" />
        <div style="position:absolute;bottom:-46px;right:-16px;">{POSTMARK_DARK_SVG}</div>
      </div>

      <div>
        <h2 style="font-size:64px;font-weight:800;line-height:0.98;letter-spacing:-0.03em;margin-bottom:14px;">
          O corredor das <span class="serif-it">três da manhã.</span>
        </h2>
        <p style="font-size:29px;line-height:1.38;color:var(--taupe);max-width:860px;">
          Onde todo prédio antigo parece maior por dentro — e alguém sempre deixou uma luz acesa.
        </p>
      </div>

      <div style="display:flex;justify-content:space-between;border-top:1px solid rgba(168,159,145,0.35);padding-top:18px;font-family:var(--f-mono);font-size:16px;color:var(--taupe);">
        <span>@SEMNUMERO.ED</span>
        <span>05 / 06</span>
      </div>
    </div>"""

    s6 = f"""
    <div style="width:1080px;height:1350px;background:var(--paper);padding:72px;display:flex;flex-direction:column;justify-content:space-between;">
      <div style="display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid var(--taupe);padding-bottom:20px;">
        <span class="pill">PORTE: LIVRE // ED. 01</span>
        <span style="font-family:var(--f-mono);font-size:16px;color:var(--graphite);">ÍNDICE DE REMESSA</span>
      </div>

      <div>
        <div style="font-family:var(--f-mono);font-size:15px;color:var(--terracotta);letter-spacing:0.08em;margin-bottom:18px;">ITENS CATALOGADOS NESTA EDIÇÃO</div>
        <div style="border-top:1px solid var(--charcoal);">
          <div style="display:flex;justify-content:space-between;padding:18px 0;border-bottom:1px solid var(--taupe);font-size:25px;">
            <span><strong>01.</strong> A chave órfã</span>
            <span style="font-family:var(--f-mono);font-size:16px;color:var(--graphite);">GUACHE · CEP S/N</span>
          </div>
          <div style="display:flex;justify-content:space-between;padding:18px 0;border-bottom:1px solid var(--taupe);font-size:25px;">
            <span><strong>02.</strong> O banco das 17h40</span>
            <span style="font-family:var(--f-mono);font-size:16px;color:var(--graphite);">ÓLEO · LUZ TARDE</span>
          </div>
          <div style="display:flex;justify-content:space-between;padding:18px 0;border-bottom:1px solid var(--taupe);font-size:25px;">
            <span><strong>03.</strong> A carta quase enviada</span>
            <span style="font-family:var(--f-mono);font-size:16px;color:var(--graphite);">NANQUIM · CARVÃO</span>
          </div>
          <div style="display:flex;justify-content:space-between;padding:18px 0;border-bottom:1px solid var(--charcoal);font-size:25px;">
            <span><strong>04.</strong> O corredor das 3h</span>
            <span style="font-family:var(--f-mono);font-size:16px;color:var(--graphite);">ÓLEO · NOTURNO</span>
          </div>
        </div>
      </div>

      <div style="background:var(--charcoal);color:var(--paper);padding:52px 42px 42px;position:relative;">
        <div style="position:absolute;top:-66px;right:18px;">{POSTMARK_DARK_SVG}</div>
        <h2 style="font-size:56px;font-weight:800;line-height:1.02;letter-spacing:-0.02em;margin-bottom:16px;">
          Qual objeto sem dono ainda mora na sua <span class="serif-it">gaveta?</span>
        </h2>
        <p style="font-family:var(--f-mono);font-size:17px;color:var(--taupe);">COMENTE ABAIXO · SALVE A PRANCHA · @SEMNUMERO.ED</p>
      </div>

      <div style="display:flex;justify-content:space-between;align-items:center;font-family:var(--f-mono);font-size:16px;color:var(--graphite);">
        <span style="font-family:var(--f-serif);font-style:italic;font-size:34px;color:var(--charcoal);">Sem Número</span>
        <span>06 / 06</span>
      </div>
    </div>"""

    return [("01.png", s1), ("02.png", s2), ("03.png", s3), ("04.png", s4), ("05.png", s5), ("06.png", s6)]


def build_editorial_slides(artes_dir: Path) -> list[tuple[str, str]]:
    e01 = img_data_uri(artes_dir / "editorial-01-porta-campo.png")
    e02 = img_data_uri(artes_dir / "editorial-02-gaveta-arquivo.png")

    def header_ui(step: int, total: int = 7, dark: bool = False) -> str:
        col = "var(--taupe)" if dark else "var(--graphite)"
        bd = "rgba(168,159,145,0.35)" if dark else "var(--taupe)"
        pct = int(round((step / total) * 100))
        return f"""
        <div>
          <div style="display:flex;justify-content:space-between;align-items:center;padding-bottom:16px;font-family:var(--f-mono);font-size:16px;color:{col};letter-spacing:0.08em;">
            <span><strong style="color:var(--terracotta);">ED. 01</strong> // ENSAIO</span>
            <span>LEITURA 2 MIN · 0{step} / 0{total}</span>
          </div>
          <div style="width:100%;height:3px;background:{bd};position:relative;">
            <div style="width:{pct}%;height:100%;background:var(--terracotta);"></div>
          </div>
        </div>"""

    s1 = f"""
    <div style="width:1080px;height:1350px;background:var(--paper);padding:76px;display:flex;flex-direction:column;justify-content:space-between;">
      {header_ui(1)}

      <div style="margin-top:20px;">
        <span class="pill" style="margin-bottom:24px;">MANIFESTO INAUGURAL</span>
        <h1 style="font-size:94px;font-weight:800;line-height:0.95;letter-spacing:-0.03em;color:var(--charcoal);">
          Por que toda ideia boa recusa <span class="serif-it">prateleira.</span>
        </h1>
      </div>

      <div style="border:1.5px solid var(--charcoal);background:var(--paper);position:relative;">
        <div style="display:flex;justify-content:space-between;padding:12px 18px;border-bottom:1px solid var(--charcoal);font-family:var(--f-mono);font-size:14px;color:var(--graphite);">
          <span>FIG. 01 // PORTA SEM NÚMERO</span>
          <span>NANQUIM &amp; GUACHE</span>
        </div>
        <img src="{e01}" style="width:100%;height:430px;object-fit:cover;display:block;" />
        <div style="position:absolute;bottom:-42px;right:-16px;">{POSTMARK_PAPER_SVG}</div>
      </div>

      <div style="display:flex;justify-content:space-between;align-items:center;border-top:1px solid var(--taupe);padding-top:18px;font-family:var(--f-mono);font-size:16px;color:var(--graphite);">
        <span>@SEMNUMERO.ED</span>
        <span>DESLIZE PARA LER →</span>
      </div>
    </div>"""

    s2 = f"""
    <div style="width:1080px;height:1350px;background:var(--paper);padding:80px;display:flex;flex-direction:column;justify-content:space-between;">
      {header_ui(2)}

      <div style="display:grid;grid-template-columns:80px 1fr;gap:32px;align-items:start;">
        <div style="font-family:var(--f-mono);font-size:15px;color:var(--taupe);border-top:2px solid var(--terracotta);padding-top:12px;">
          § 01<br/>TESE
        </div>
        <div>
          <h2 style="font-size:66px;font-weight:800;line-height:1.0;letter-spacing:-0.03em;color:var(--charcoal);margin-bottom:34px;">
            A tirania da <span class="serif-it">gaveta única.</span>
          </h2>
          <p style="font-size:35px;line-height:1.45;color:var(--graphite);margin-bottom:32px;">
            A internet inteira tenta transformar curiosidade em fórmula. Antes mesmo de uma ideia respirar, já te cobram um nicho, uma frequência e um rótulo fácil de engolir.
          </p>
          <p style="font-size:35px;line-height:1.45;color:var(--charcoal);font-weight:700;border-left:4px solid var(--terracotta);padding-left:24px;">
            Só que nada realmente vivo nasce dentro de uma caixa fechada.
          </p>
        </div>
      </div>

      <div style="display:flex;justify-content:space-between;border-top:1px solid var(--taupe);padding-top:18px;font-family:var(--f-mono);font-size:16px;color:var(--graphite);">
        <span>PORTE: LIVRE</span>
        <span>02 / 07 →</span>
      </div>
    </div>"""

    s3 = f"""
    <div style="width:1080px;height:1350px;background:var(--paper);padding:76px;display:flex;flex-direction:column;justify-content:space-between;">
      {header_ui(3)}

      <div>
        <div style="font-family:var(--f-mono);font-size:15px;color:var(--terracotta);margin-bottom:12px;">§ 02 // ARQUIVO FORA DE ORDEM</div>
        <h2 style="font-size:58px;font-weight:800;line-height:1.0;letter-spacing:-0.03em;color:var(--charcoal);margin-bottom:22px;">
          O que sobra no <span class="serif-it">desvio.</span>
        </h2>
        <p style="font-size:32px;line-height:1.42;color:var(--graphite);max-width:880px;">
          As coisas que realmente ficam na memória quase sempre moram entre um pensamento absurdo, um detalhe de rua e uma pergunta sem resposta imediata.
        </p>
      </div>

      <div style="border:1.5px solid var(--charcoal);background:var(--paper);position:relative;">
        <div style="display:flex;justify-content:space-between;padding:12px 18px;border-bottom:1px solid var(--charcoal);font-family:var(--f-mono);font-size:14px;color:var(--graphite);">
          <span>FIG. 02 // GAVETA ABERTA</span>
          <span>CARVÃO &amp; BICO DE PENA</span>
        </div>
        <img src="{e02}" style="width:100%;height:450px;object-fit:cover;display:block;" />
      </div>

      <div style="display:flex;justify-content:space-between;border-top:1px solid var(--taupe);padding-top:18px;font-family:var(--f-mono);font-size:16px;color:var(--graphite);">
        <span>@SEMNUMERO.ED</span>
        <span>03 / 07 →</span>
      </div>
    </div>"""

    s4 = f"""
    <div style="width:1080px;height:1350px;background:var(--charcoal);padding:80px;display:flex;flex-direction:column;justify-content:space-between;color:var(--paper);position:relative;">
      {header_ui(4, dark=True)}

      <div style="position:relative;padding:24px 0;">
        <div style="margin-bottom:34px;">{POSTMARK_DARK_SVG}</div>
        <blockquote style="font-family:var(--f-serif);font-style:italic;font-size:96px;line-height:1.02;color:var(--paper);font-weight:400;">
          “O algoritmo pede nicho. A curiosidade pede <span style="color:var(--terracotta);">desvio.</span>”
        </blockquote>
        <div style="width:120px;height:4px;background:var(--terracotta);margin-top:44px;"></div>
      </div>

      <div style="display:flex;justify-content:space-between;border-top:1px solid rgba(168,159,145,0.35);padding-top:18px;font-family:var(--f-mono);font-size:16px;color:var(--taupe);">
        <span>NOTA // 04 · SALVE PARA LEMBRAR</span>
        <span>04 / 07 →</span>
      </div>
    </div>"""

    s5 = f"""
    <div style="width:1080px;height:1350px;background:var(--paper);padding:80px;display:flex;flex-direction:column;justify-content:space-between;position:relative;">
      {header_ui(5)}

      <div style="display:grid;grid-template-columns:80px 1fr;gap:32px;align-items:start;">
        <div style="font-family:var(--f-mono);font-size:15px;color:var(--taupe);border-top:2px solid var(--terracotta);padding-top:12px;">
          § 03<br/>OLHAR
        </div>
        <div>
          <h2 style="font-size:66px;font-weight:800;line-height:1.0;letter-spacing:-0.03em;color:var(--charcoal);margin-bottom:34px;">
            Unidade sem <span class="serif-it">prisão.</span>
          </h2>
          <p style="font-size:35px;line-height:1.45;color:var(--graphite);margin-bottom:32px;">
            Quando a estética e o ponto de vista são firmes, o assunto não precisa pedir licença.
          </p>
          <p style="font-size:35px;line-height:1.45;color:var(--charcoal);">
            O mesmo caderno consegue abrigar <strong style="color:var(--terracotta);">de um futuro tecnológico a uma chave esquecida</strong> — porque quem assina a coerência é o olhar, não o tema.
          </p>
        </div>
      </div>

      <div style="display:flex;justify-content:space-between;align-items:center;border-top:1px solid var(--taupe);padding-top:18px;font-family:var(--f-mono);font-size:16px;color:var(--graphite);">
        <span>ENDEREÇO S/N · @SEMNUMERO.ED</span>
        <span>05 / 07 →</span>
      </div>
    </div>"""

    s6 = f"""
    <div style="width:1080px;height:1350px;background:var(--paper);padding:76px;display:flex;flex-direction:column;justify-content:space-between;">
      {header_ui(6)}

      <div>
        <div style="font-family:var(--f-mono);font-size:15px;color:var(--terracotta);margin-bottom:12px;">§ 04 // PROTOCOLO DO CORREIO</div>
        <h2 style="font-size:60px;font-weight:800;line-height:1.0;letter-spacing:-0.03em;color:var(--charcoal);margin-bottom:34px;">
          O pacto da <span class="serif-it">Sem Número.</span>
        </h2>

        <div style="display:flex;flex-direction:column;gap:20px;">
          <div style="border:1.5px solid var(--charcoal);padding:26px 28px;background:#EAE3D6;display:flex;gap:24px;align-items:flex-start;">
            <span class="pill" style="font-size:16px;padding:8px 16px;">01</span>
            <div>
              <strong style="font-size:30px;display:block;margin-bottom:6px;">Assunto 100% livre</strong>
              <span style="font-size:24px;color:var(--graphite);">Ficção, cinema, comportamento ou qualquer coisa que mereça um segundo olhar.</span>
            </div>
          </div>

          <div style="border:1.5px solid var(--charcoal);padding:26px 28px;background:var(--paper);display:flex;gap:24px;align-items:flex-start;">
            <span class="pill dark" style="font-size:16px;padding:8px 16px;">02</span>
            <div>
              <strong style="font-size:30px;display:block;margin-bottom:6px;">Paleta travada (60–30–10)</strong>
              <span style="font-size:24px;color:var(--graphite);">Sempre Papel Algodão, Carvão Quente e um único risco Terracota.</span>
            </div>
          </div>

          <div style="border:1.5px solid var(--charcoal);padding:26px 28px;background:var(--paper);display:flex;gap:24px;align-items:flex-start;">
            <span class="pill" style="font-size:16px;padding:8px 16px;">03</span>
            <div>
              <strong style="font-size:30px;display:block;margin-bottom:6px;">Ritmo de revista impressa</strong>
              <span style="font-size:24px;color:var(--graphite);">Menos pressa de feed, mais peso de página guardada.</span>
            </div>
          </div>
        </div>
      </div>

      <div style="display:flex;justify-content:space-between;border-top:1px solid var(--taupe);padding-top:18px;font-family:var(--f-mono);font-size:16px;color:var(--graphite);">
        <span>@SEMNUMERO.ED</span>
        <span>06 / 07 →</span>
      </div>
    </div>"""

    s7 = f"""
    <div style="width:1080px;height:1350px;background:var(--paper);padding:76px;display:flex;flex-direction:column;justify-content:space-between;">
      {header_ui(7)}

      <div style="border:2px solid var(--charcoal);padding:52px;background:#EAE3D6;position:relative;">
        <div style="position:absolute;top:-38px;right:20px;">{POSTMARK_PAPER_SVG}</div>
        <span class="pill" style="margin-bottom:28px;">PORTE: LIVRE</span>
        <h2 style="font-size:66px;font-weight:800;line-height:0.98;letter-spacing:-0.03em;color:var(--charcoal);margin-bottom:24px;">
          Qual assunto <span class="serif-it">fora de catálogo</span> você quer ver aqui?
        </h2>
        <p style="font-size:30px;line-height:1.4;color:var(--graphite);">
          A S/N nasce hoje como arquivo aberto para ideias sem endereço fixo. Deixe uma pauta nos comentários.
        </p>
      </div>

      <div style="display:flex;justify-content:space-between;align-items:flex-end;border-top:1px solid var(--taupe);padding-top:22px;">
        <div>
          <div style="font-family:var(--f-serif);font-style:italic;font-size:48px;line-height:1;color:var(--charcoal);">Sem Número</div>
          <div style="font-family:var(--f-mono);font-size:16px;color:var(--graphite);margin-top:8px;">@SEMNUMERO.ED · ED. 01 // ENSAIO</div>
        </div>
        <span style="font-family:var(--f-mono);font-size:17px;color:var(--terracotta);font-weight:700;">07 / 07</span>
      </div>
    </div>"""

    return [("01.png", s1), ("02.png", s2), ("03.png", s3), ("04.png", s4), ("05.png", s5), ("06.png", s6), ("07.png", s7)]


def main() -> None:
    repo = Path(__file__).resolve().parent.parent
    ed_dir = repo / "edicoes" / "ed-01-sem-endereco"
    artes_dir = ed_dir / "artes"
    out_art = ed_dir / "exports" / "carrossel-arte"
    out_ed = ed_dir / "exports" / "carrossel-editorial"
    out_art.mkdir(parents=True, exist_ok=True)
    out_ed.mkdir(parents=True, exist_ok=True)

    chrome = find_chrome()
    print(f"[S/N ED.01] Chrome: {chrome}")

    with tempfile.TemporaryDirectory(prefix="sn_ed01_") as tmp_str:
        tmp = Path(tmp_str)
        for idx, (fname, html) in enumerate(build_art_slides(artes_dir), start=1):
            print(f"[S/N ED.01] Renderizando carrossel-arte/{fname}...")
            render_slide(chrome, tmp, f"art_{idx}", html, out_art / fname, seed=100 + idx)

        for idx, (fname, html) in enumerate(build_editorial_slides(artes_dir), start=1):
            print(f"[S/N ED.01] Renderizando carrossel-editorial/{fname}...")
            render_slide(chrome, tmp, f"ed_{idx}", html, out_ed / fname, seed=200 + idx)

    print("[S/N ED.01] Todos os 13 slides 1080x1350 renderizados!")


if __name__ == "__main__":
    main()
