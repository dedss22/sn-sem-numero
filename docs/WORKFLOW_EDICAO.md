# Workflow de Produção de uma Edição (`ED. XX`)

Este é o processo passo a passo que qualquer agente (ou você mesmo) deve seguir para transformar **1 ideia livre** em uma **Edição Completa da `S/N` (`@semnumero.ed`)**.

---

## Passo 1 — Definir o Número e Slug da Edição
1. Liste `edicoes/` para descobrir o próximo número (`ED. 01`, `ED. 02`, ...).
2. Crie a pasta `edicoes/ed-XX-<slug-curto>/` copiando os 4 moldes de `templates/edicao-modelo/`.

## Passo 2 — Definir a Bíblia Visual da Edição (`00-brief.md`)
Antes de escrever prompts:
- Resuma a ideia em 1 frase com o tom **criativo-inteligente** (ironia leve + fundo verdadeiro).
- Defina o **sujeito/objeto recorrente** (para aparecer tanto no Reel quanto no Carrossel Ilustrativo e na capa do Artigo).
- Escolha **1 detalhe específico em Terracota `#C84B28`** dentro da cena real (ex.: um botão de elevador, uma etiqueta de chave, um selo de carta, um luminoso apagado) — isso evita cores artificiais e amarra a fotografia à paleta.

## Passo 3 — Roteirizar o Reel para Google Flow (`01-reel-flow.md`)
- Quebre em **4 cenas de 4 a 6 segundos** (`Gancho 0-4s` → `Detalhe tátil` → `Consequência absurda` → `Respiro final`).
- Escreva os 4 prompts **em inglês**, seguindo a fórmula:
  `[Camera movement] + [Subject & action] + [Environment & practical lighting] + [Terracotta physical detail] + [Style Lock de GOOGLE_FLOW_STYLE_LOCK.md] + [Ambient SFX]`
- Defina o texto do **Micro-Carimbo de Abertura (`0.9s`)** e o texto de fechamento da **Vinheta "Carimbo Postal S/N" (`2.2s`)**.

## Passo 4 — Roteirizar o Carrossel Ilustrativo (`02-carrossel-ilustrativo.md`)
- Estruture **6 slides (`4:5`)**:
  - `01` Capa (Modo A: Full-Bleed + Carimbo)
  - `02` O Conceito (Modo B: Moldura Selo Picotado)
  - `03` Cena Cotidiana (Modo A)
  - `04` Ficha Técnica Irônica (Modo B)
  - `05` A Virada (Modo A)
  - `06` Fechamento + Pergunta (`@semnumero.ed`)
- Para cada slide com arte, gere o prompt em inglês travado com o sufixo de imagem de `GOOGLE_FLOW_STYLE_LOCK.md`.

## Passo 5 — Escrever o Carrossel Artigo + Legenda (`03-carrossel-artigo.md`)
- Transforme a ideia em um **micro-ensaio de 7 slides (`4:5`)**:
  - `01` Capa em `#F2EDE4` (manchete + 1 imagem recortada)
  - `02` Abertura / Tese (`≤ 55 palavras`)
  - `03` Argumento 1 (`≤ 55 palavras` + destaque em `#C84B28`)
  - `04` **Quebra Dark (`#141312`)** — 1 frase de impacto em `Instrument Serif` itálico
  - `05` Argumento 2 / Virada (`≤ 55 palavras`)
  - `06` Síntese em 3 pontos (`01 / 02 / 03`)
  - `07` Pergunta aberta de debate + `@semnumero.ed`
- Inclua no final a **legenda pronta para postar** e 3–5 hashtags editoriais discretas.
