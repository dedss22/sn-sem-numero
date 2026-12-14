# Estudo de Motion — Animação de Início e Fim para Vídeos (`S/N`)

> **Veredito técnico sobre abertura vs. fechamento em Reels/TikTok:**
> **NÃO** coloque uma vinheta fechada de logotipo de 2–3 segundos no segundo `0.0`. No Instagram Reels, os primeiros **1,5 segundos** definem se a pessoa continua assistindo ou desliza. Uma tela preta com logo no começo derruba retenção.
>
> **A solução ideal da Direção 07:** dividir a marca em **duas animações complementares**:
> 1. **Abertura (0.0s → 1.4s):** *Micro-Carimbo Transparente* diretamente **por cima da Cena 1 já em movimento**.
> 2. **Fechamento / Outro (últimos 2.4s):** *Vinheta Oficial "Carimbo Postal S/N"* em tela cheia (`#141312` ou `#F2EDE4`), que transforma o fim do vídeo em assinatura de estúdio.

---

## 1. Abertura — Micro-Carimbo Transparente (`0.0s → 1.4s`)

**Objetivo:** Identificar sua marca imediatamente sem roubar nem 1 frame da cena gerada no Google Flow.

| Tempo | Evento Visual | Áudio / SFX |
| :--- | :--- | :--- |
| `0.00s` | **Cena 1 do Google Flow já entra viva** (ação/imagem desde o primeiro frame) | Som ambiente nativo da cena |
| `0.14s` | Etiqueta serrilhada `REMESSA // ED. XX` desliza da esquerda no topo seguro (`y: 230px`) | Micro-clique mecânico seco (`-14dB`) |
| `0.24s` | Carimbo circular `ENDEREÇO S/N` (`assets/brand/carimbo-ondulado.svg`) aparece no canto superior direito com impacto (`scale 1.25 → 1.0`, `opacity 0 → 0.9`) | Som sutil de papel/carimbo |
| `1.08s – 1.26s` | Ambos saem com fade rápido de `0.18s`, deixando o vídeo limpo para o espectador | — |

---

## 2. Fechamento (Outro) — Vinheta "Carimbo Postal S/N" (`2.4s`)

**Objetivo:** Criar um momento memorável, tátil e colecionável que amarra qualquer vídeo maluco à estética do perfil.

### Variantes de Fundo
- **Padrão Cinema (padrão):** Fundo `Carvão Quente #141312` com textura leve de película.
- **Variante Editorial (para vídeos diurnos claros):** Fundo `Papel Algodão #F2EDE4`.

### Timeline Frame a Frame (`2.40s` totais)

| Janela | Camada / Ação | Curva & Física | Áudio / SFX |
| :--- | :--- | :--- | :--- |
| `0.00s – 0.20s` | Corte seco da última cena do vídeo para a base texturizada `#141312` | Sem fade meloso (corte seco estilo cinema) | Corte seco do áudio ambiente ou cauda de reverb (`0.2s`) |
| `0.20s – 0.62s` | **Selo Postal Picotado** (`assets/brand/selo-postal-dark.svg`) entra centralizado com leve queda física (`scale 1.12 → 1.0`, rotação `-3° → 0°`). A **barra diagonal Terracota `/`** risca o centro de baixo para cima (`clip-path` wipe) | Ease-out rápido com micro-rebote de papel | Som curto de folha pesada assentando |
| `0.72s – 0.90s` | **Carimbo Circular + 4 Linhas Onduladas** (`carimbo-ondulado.svg`) bate no canto superior direito do selo (`scale 1.45 → 1.0`, leve *camera shake* de até `4px` no quadro inteiro durante 4 frames) | Impacto seco de borracha no papel | **SFX assinatura:** batida seca de carimbo postal + leve eco |
| `1.05s – 2.40s` | Trava final de leitura: `Sem Número` (`Instrument Serif` itálico), `@semnumero.ed • ED. XX` (`Space Mono`) e etiqueta `PORTE: LIVRE` estabilizam para looping limpo | Hold estático (leitura confortável) | Silêncio limpo ou nota final da trilha |

---

## 3. Arquivos Prontos & Como Gerar para Novas Edições

Os arquivos renderizados em `1080×1920` @ `30fps` com áudio mecânico já estão disponíveis em `assets/motion/`:
- `vinheta-outro-carvao-1080x1920.mp4` (`2.4s`, fundo `#141312` + grão 35mm)
- `vinheta-outro-papel-1080x1920.mp4` (`2.4s`, fundo `#F2EDE4` + grão 35mm)
- `intro-micro-carimbo-alpha.webm` (`1.4s`, VP9 transparente com canal alpha)
- `intro-micro-carimbo-demo.mp4` (`1.4s`, preview composto sobre cena escura)
- `overlays/*.png` (`selo-postal-dark.png`, `selo-postal-paper.png`, `carimbo-ondulado.png`, `etiqueta-serrilhada.png`, `marca-dagua-sn.png`)

Para gerar as vinhetas com o código de uma nova edição (ex.: `ED. 02`), execute na raiz do repositório:
```bash
python scripts/render_vinheta.py --ed "ED. 02"
```
Os arquivos saem em `edicoes/ed-02-<slug>/motion/` (ou `edicoes/ed-02/motion/` se a pasta da edição ainda não existir), sem tocar nos arquivos oficiais de `assets/motion/`. Opções:
- `--out <pasta>`: grava em outra pasta.
- `--oficial`: grava em `assets/motion/` e substitui as vinhetas exibidas no hub.

Requisitos: Python 3.10+ com `numpy` e `Pillow`, `ffmpeg` (com `libx264`, `libvpx-vp9` e `libopus`), Google Chrome ou Edge e internet para baixar as fontes.

### Alternativa Manual no CapCut / Edits (Sem Código)
1. Baixe `vinheta-outro-carvao-1080x1920.mp4` (ou `papel`) + os PNGs transparentes de `assets/motion/overlays/`.
2. Salve um **Projeto-Molde** no CapCut chamado `SN_OUTRO_MOLDE` com os últimos `2.4s` já posicionados.
3. No início do vídeo (`0.14s`), sobreponha `etiqueta-serrilhada.png` e `carimbo-ondulado.png` por cerca de `1.1s` (saída com fade até `1.26s`), ou use direto o `intro-micro-carimbo-alpha.webm`.
