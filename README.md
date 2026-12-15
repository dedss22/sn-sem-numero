# S/N — Sem Número (`@semnumero.ed`)

> **Onde moram as ideias que recusam número de porta.**
> Estúdio editorial, portfólio visual e laboratório de mídia com IA. Temas 100% livres — ficção, comportamento, cultura, objetos improváveis e ensaios visuais — sempre unificados pela mesma direção de arte.

---

## Direção Visual Oficial (Proposta 07 — Cult Experimental)

A identidade da **`S/N`** trata cada publicação como uma remessa de um **correio clandestino de ideias**: contraste entre papel tátil e carvão cinematográfico, selos postais picotados, carimbos ondulados de *"Endereço S/N"*, etiquetas serrilhadas e ironia inteligente.

### Paleta Travada (Regra 60–30–10)

| Token | Nome | HEX | Proporção | Uso |
| :--- | :--- | :--- | :---: | :--- |
| `--sn-paper` | Papel Algodão | `#F2EDE4` | `60%` | Base clara, Carrossel Artigo, selos e molduras |
| `--sn-charcoal` | Carvão Quente | `#141312` | `60%` / `20%` | Base escura de cinema, quebra dark e gradientes |
| `--sn-graphite` | Grafite | `#2A2826` | `10–30%` | Corpo de texto longo e planos secundários |
| `--sn-taupe` | Areia / Taupe | `#A89F91` | estrutura | Linhas `1px`, picotes, paginação e metadados |
| `--sn-terracotta` | Terracota Editorial | `#C84B28` | `≤ 10%` | Única cor-assinatura: carimbos, `/` e destaques |

> **Regra absoluta:** Zero `#FFFFFF`, zero `#000000` e zero cores neon.

### Tipografia
- **Display & Corpo:** `Bricolage Grotesque` (800 nos títulos / 400–500 no texto)
- **Ênfase Poética:** `Instrument Serif` *(sempre em itálico no destaque e em "Sem Número")*
- **Metadados & Selos:** `Space Mono`

---

## Estrutura de Cada Edição (Grid de 3 Colunas)

Cada ideia gera **1 linha completa** no perfil do Instagram:
1. **Coluna 1 — Reel (`9:16`, `1080×1920`):** Clipes no **Google Flow (Veo)** + Micro-carimbo de abertura (`1.4s`) + Vinheta final *"Carimbo Postal S/N"* (`2.4s`) + preset de cor no CapCut/Edits.
2. **Coluna 2 — Carrossel Ilustrativo (`4:5`, `1080×1350`):** 5–7 slides visuais com arte protagonista, poucas palavras e carimbo `S/N` aplicado nas fotos.
3. **Coluna 3 — Carrossel Artigo (`4:5`, `1080×1350`):** 6–8 slides editoriais em Papel Algodão `#F2EDE4` com Slide 04 em quebra dark `#141312`.

---

## Vitrine Interativa & Documentação

- **Site Online (GitHub Pages):** https://dedss22.github.io/sn-sem-numero/
- **Central Oficial (`index.html`):** [`index.html`](index.html)
- **Brandboard Oficial (Proposta 07):** [`brandboard/identidade-oficial-07.html`](brandboard/identidade-oficial-07.html)
- **13 Logomarcas Vetorizadas & Formas de Aplicação:** [`brandboard/logomarcas-e-aplicacoes.html`](brandboard/logomarcas-e-aplicacoes.html)
- **Estúdio de Motion + Vinhetas Renderizadas (.MP4/.WebM) + Testador:** [`brandboard/motion-e-imagens.html`](brandboard/motion-e-imagens.html)
- **Kit Perfil Instagram (Corte Circular, Username, Bio & Destaques):** [`brandboard/perfil-instagram.html`](brandboard/perfil-instagram.html) + [`docs/PERFIL_INSTAGRAM.md`](docs/PERFIL_INSTAGRAM.md) + [`assets/instagram/`](assets/instagram/)
- **Vinhetas & Overlays Prontos:** [`assets/motion/`](assets/motion/) (`vinheta-outro-carvao-1080x1920.mp4`, `vinheta-outro-papel-1080x1920.mp4`, `intro-micro-carimbo-alpha.webm`, `intro-micro-carimbo-demo.mp4` e `overlays/*.png`)
- **Gerador Automático de Vinheta por Edição:** `python scripts/render_vinheta.py --ed "ED. 02"`
- **Estudo de Animação em Vídeo:** [`docs/MOTION_BUMPER.md`](docs/MOTION_BUMPER.md)
- **Guia de Aplicação em Imagens:** [`docs/IMAGE_APPLICATION.md`](docs/IMAGE_APPLICATION.md)
- **Workflow de Produção de Edições:** [`docs/WORKFLOW_EDICAO.md`](docs/WORKFLOW_EDICAO.md)
- **Prompts Travados (Google Flow + CapCut):** [`prompts/`](prompts/)

---

## Como Qualquer IA ou Agente Contribui Neste Repositório

Este projeto segue o padrão **Agent-First** via [`AGENTS.md`](AGENTS.md), [`CLAUDE.md`](CLAUDE.md) e [`GEMINI.md`](GEMINI.md). Ao abrir o repositório em ferramentas como **Antigravity**, **Claude Code**, **Codex**, **Cursor** ou **Gemini CLI**, basta pedir algo como:

> *"Leia o AGENTS.md e crie a Edição 01 sobre [sua ideia maluca] dentro de `edicoes/ed-01-<slug>/`."*

A IA já sabe exatamente a paleta, o tom de voz, os prompts do Google Flow, o layout dos 2 carrosséis e os arquivos que precisa entregar.
