# Estudo de Motion — Animação de Início e Fim para Vídeos (`S/N`)

> **Veredito técnico sobre abertura vs. fechamento em Reels/TikTok:**
> **NÃO** coloque uma vinheta fechada de logotipo de 2–3 segundos no segundo `0.0`. No Instagram Reels, os primeiros **1,5 segundos** definem se a pessoa continua assistindo ou desliza. Uma tela preta com logo no começo derruba retenção.
>
> **A solução ideal da Direção 07:** dividir a marca em **duas animações complementares**:
> 1. **Abertura (0.0s → 0.9s):** *Micro-Carimbo Transparente* diretamente **por cima da Cena 1 já em movimento**.
> 2. **Fechamento / Outro (últimos 2.2s):** *Vinheta Oficial "Carimbo Postal S/N"* em tela cheia (`#141312` ou `#F2EDE4`), que transforma o fim do vídeo em assinatura de estúdio.

---

## 1. Abertura — Micro-Carimbo Transparente (`0.0s → 0.9s`)

**Objetivo:** Identificar sua marca imediatamente sem roubar nem 1 frame da cena gerada no Google Flow.

| Tempo | Evento Visual | Áudio / SFX |
| :--- | :--- | :--- |
| `0.00s` | **Cena 1 do Google Flow já entra viva** (ação/imagem desde o primeiro frame) | Som ambiente nativo da cena |
| `0.15s` | Etiqueta serrilhada `REMESSA // ED. XX` desliza da esquerda no topo seguro (`y: 230px`) | Micro-clique mecânico seco (`-14dB`) |
| `0.25s` | Carimbo circular `ENDEREÇO S/N` (`assets/brand/carimbo-ondulado.svg`) aparece no canto superior direito com impacto (`scale 1.25 → 1.0`, `opacity 0 → 0.9`) | Som sutil de papel/carimbo |
| `0.90s` | Ambos fazem corte seco (ou fade rápido de `0.12s`), deixando o vídeo limpo para o espectador | — |

---

## 2. Fechamento (Outro) — Vinheta "Carimbo Postal S/N" (`2.2s`)

**Objetivo:** Criar um momento memorável, tátil e colecionável que amarra qualquer vídeo maluco à estética do perfil.

### Variantes de Fundo
- **Padrão Cinema (padrão):** Fundo `Carvão Quente #141312` com textura leve de película.
- **Variante Editorial (para vídeos diurnos claros):** Fundo `Papel Algodão #F2EDE4`.

### Timeline Frame a Frame (`2.20s` totais)

| Janela | Camada / Ação | Curva & Física | Áudio / SFX |
| :--- | :--- | :--- | :--- |
| `0.00s – 0.20s` | Corte seco da última cena do vídeo para a base texturizada `#141312` | Sem fade meloso (corte seco estilo cinema) | Corte seco do áudio ambiente ou cauda de reverb (`0.2s`) |
| `0.20s – 0.65s` | **Selo Postal Picotado** (`assets/brand/selo-postal-dark.svg`) entra centralizado com leve queda física (`scale 1.12 → 1.0`, rotação `-3° → 0°`). A **barra diagonal Terracota `/`** risca o centro de baixo para cima (`clip-path` wipe) | Ease-out rápido com micro-rebote de papel | Som curto de folha pesada assentando |
| `0.65s – 1.15s` | **Carimbo Circular + 4 Linhas Onduladas** (`carimbo-ondulado.svg`) bate no canto superior direito do selo (`scale 1.45 → 1.0`, leve `2px` de *camera shake* horizontal/vertical no quadro inteiro durante 3 frames) | Impacto seco de borracha no papel | **SFX assinatura:** batida seca de carimbo postal + leve eco |
| `1.15s – 2.20s` | Trava final de leitura: `Sem Número` (`Instrument Serif` itálico), `@semnumero.ed • ED. XX` (`Space Mono`) e etiqueta `PORTE: LIVRE` estabilizam para looping limpo | Hold estático (leitura confortável) | Silêncio limpo ou nota final da trilha |

---

## 3. Como Montar Hoje no CapCut / Edits (Sem Programar)

1. Exporte os arquivos de `assets/brand/` em PNG transparente (ou use o simulador em [`brandboard/motion-e-imagens.html`](../brandboard/motion-e-imagens.html) para visualizar o timing exato).
2. Salve um **Projeto-Molde** no CapCut chamado `SN_OUTRO_MOLDE` com os últimos `2.2s` já montados:
   - Camada 1: Fundo `#141312` (ou `#F2EDE4`) com overlay de grão 35mm.
   - Camada 2: `selo-postal-dark.svg` (animação entrada *Pop/Zoom leve* `0.3s`).
   - Camada 3: `carimbo-ondulado.svg` entrando em `+0.45s` com animação *Bater/Impacto* + SFX de carimbo (`stamp thump`).
   - Camada 4: Texto editável `ED. XX` em `Space Mono` (`#A89F91`).
3. Em toda edição nova, você só duplica o molde e troca `ED. 01` → `ED. 02`.
