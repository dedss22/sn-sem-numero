# AGENTS.md — Guia de Operação para Agentes de IA (`S/N — Sem Número`)

> **Leia este arquivo primeiro.** Ele define tudo o que você (qualquer IA, LLM ou agente autônomo) precisa saber para criar, revisar ou expandir conteúdos e ferramentas dentro do projeto **`S/N` (`@semnumero.ed`)**.

---

## 1. O que é este projeto?

**`S/N` (Sem Número)** é um perfil autoral no Instagram (`@semnumero.ed`) focado em **portfólio visual, crescimento orgânico e experimentação criativa com IA**.
- **Tema:** **100% livre** ("sobre tudo, desde que seja bem interessante") — ficção curta, cenas absurdas do cotidiano, cultura, comportamento, objetos/lugares improváveis e curiosidades.
- **Tom de voz:** **Criativo-inteligente** — ironia leve + reflexão real, sem pose acadêmica e sem linguagem clichê de internet/marketing.
- **Direção Visual Oficial:** **Proposta 07 — Editorial Experimental / Cult Contemporâneo (*Selo Postal "Endereço S/N"*)**.
  - A marca opera como um **correio clandestino de ensaios e cenas sem CEP**: usa selos postais picotados, carimbos ondulados de cancelamento, etiquetas serrilhadas e choques calculados de escala tipográfica.
- **Arquitetura do Feed (3 Colunas = 1 Edição):**
  Cada tema vira uma edição numerada (`ED. 01`, `ED. 02`, `ED. 03`...) fechando **1 linha inteira no grid do Instagram**:
  1. **Coluna 1 — Reel (`9:16`, `1080×1920`, 15–25s):** vídeos gerados no **Google Flow (Veo)** + acabamento/preset de cor e micro-carimbo/vinheta no **CapCut / Edits**.
  2. **Coluna 2 — Carrossel Ilustrativo (`4:5`, `1080×1350`, 5–7 slides):** vitrine estética de alto impacto, pouquíssimo texto, imagens geradas com o mesmo DNA visual + carimbos `S/N`.
  3. **Coluna 3 — Carrossel Artigo (`4:5`, `1080×1350`, 6–8 slides):** ensaio editorial em **Papel Algodão (`#F2EDE4`)** com slide de quebra dark (`#141312`) no Slide 04, feito para gerar salvamentos e comentários.

---

## 2. Regras Inegociáveis (NUNCA quebrar)

1. **Paleta Travada 60–30–10 (`tokens/brand-tokens.json`):**
   - `Papel Algodão`: `#F2EDE4` (60% base clara — fundo de leitura, selos e molduras)
   - `Carvão Quente`: `#141312` (60% base escura / 20% contraste — capas escuras, quebras dark, selos)
   - `Grafite`: `#2A2826` (10–30% apoio — texto corrido longo e planos médios)
   - `Areia / Taupe`: `#A89F91` (estrutura — fios `1px`, picotes, paginação, metadados)
   - `Terracota Editorial`: `#C84B28` (máx. 10% — única cor-assinatura: carimbos, barra `/`, etiquetas serrilhadas e itálicos de impacto)
   - **PROIBIDO:** `#FFFFFF` (branco puro), `#000000` (preto puro), qualquer cor neon ou gradiente colorido fora dessa paleta.
2. **Tipografia Travada:**
   - **Display & Corpo:** `Bricolage Grotesque` (800 para manchetes de impacto; 400/500 para leitura)
   - **Ênfase Poética/Irônica:** `Instrument Serif` (*sempre em itálico* para 1–2 palavras-chave no meio da manchete e na assinatura `Sem Número`)
   - **Carimbos & Metadados:** `Space Mono` (etiquetas serrilhadas, `ED. XX`, `01/07`, selo postal)
3. **Respeito à Paleta nos Vídeos e Imagens de IA:**
   - Todo prompt de vídeo (Google Flow) ou imagem (Whisk/Imagen) DEVE incluir o sufixo padrão de [`prompts/GOOGLE_FLOW_STYLE_LOCK.md`](prompts/GOOGLE_FLOW_STYLE_LOCK.md).
4. **Retenção em Vídeo (`docs/MOTION_BUMPER.md`):**
   - **NUNCA** coloque vinheta ou logo fechada no segundo `0.0` do Reel. A abertura usa apenas um **Micro-Carimbo Transparente (1.4s)** sobre a Cena 1 já rodando; a **Vinheta Completa "Carimbo Postal S/N" (2.4s)** entra apenas no **final** (Outro).

---

## 3. Mapa do Repositório

| Caminho | Para que serve |
| :--- | :--- |
| [`tokens/brand-tokens.json`](tokens/brand-tokens.json) / [`.css`](tokens/brand-tokens.css) | Fonte da verdade de cores, fontes, proporções e safe zones |
| [`docs/BRAND_SYSTEM.md`](docs/BRAND_SYSTEM.md) | Manual completo da Direção 07 (manifesto, monograma, tom, grid) |
| [`docs/MOTION_BUMPER.md`](docs/MOTION_BUMPER.md) | Estudo de animação Intro (1.4s) + Outro "Carimbo Postal S/N" (2.4s) |
| [`docs/IMAGE_APPLICATION.md`](docs/IMAGE_APPLICATION.md) | Como aplicar carimbos, selos e tipografia sobre fotos e slides |
| [`docs/WORKFLOW_EDICAO.md`](docs/WORKFLOW_EDICAO.md) | Passo a passo determinístico para criar uma nova edição (`ED. XX`) |
| [`prompts/GOOGLE_FLOW_STYLE_LOCK.md`](prompts/GOOGLE_FLOW_STYLE_LOCK.md) | Blocos prontos em inglês para travar cor e estética no Flow/Imagen |
| [`prompts/CAPCUT_COLOR_PRESET.md`](prompts/CAPCUT_COLOR_PRESET.md) | Sliders exatos de cor no CapCut/Edits e padrão de legenda |
| [`assets/brand/`](assets/brand/) | 13 SVGs vetorizados (`monograma-sn-*`, `lockup-*`, `selo-postal-*`, `carimbo-*`, `etiqueta-serrilhada`, `marca-dagua-video`, `avatar-instagram`) |
| [`assets/motion/`](assets/motion/) | Vinhetas renderizadas em `1080×1920` (`.mp4` Carvão/Papel, `.webm` alpha, demo e `overlays/*.png`) |
| [`scripts/render_vinheta.py`](scripts/render_vinheta.py) | Script reprodutível para regerar vinhetas e overlays com `--ed "ED. XX"` |
| [`assets/instagram/`](assets/instagram/) | 3 avatares PNG `1080×1080` calibrados para o recorte circular + 4 capas de Destaques `1080×1920` |
| [`docs/PERFIL_INSTAGRAM.md`](docs/PERFIL_INSTAGRAM.md) | Username, Nome, Categoria, Bio oficial (Fusão Bio 1+3) e ordem de postagem |
| [`scripts/render_instagram_kit.py`](scripts/render_instagram_kit.py) | Script reprodutível para regerar os PNGs de perfil e destaques |
| [`brandboard/perfil-instagram.html`](brandboard/perfil-instagram.html) | Simulador de corte circular (32px–110px, Dark/Light) + botões de copiar Bio e baixar PNGs |
| [`index.html`](index.html) | Hub central da marca (entrypoint do GitHub Pages) |
| [`brandboard/identidade-oficial-07.html`](brandboard/identidade-oficial-07.html) | Prancha completa interativa da identidade visual |
| [`brandboard/logomarcas-e-aplicacoes.html`](brandboard/logomarcas-e-aplicacoes.html) | Vitrine das 13 logomarcas vetorizadas + formas de aplicação + download/cópia SVG |
| [`brandboard/motion-e-imagens.html`](brandboard/motion-e-imagens.html) | Simulador interativo + players das vinhetas renderizadas + testador de imagens |
| [`templates/edicao-modelo/`](templates/edicao-modelo/) | Moldes prontos (`00-brief.md` a `03-carrossel-artigo.md`) para clonar em `edicoes/` |
| [`edicoes/`](edicoes/) | Onde ficam as edições criadas (`ed-01-<slug>/`, `ed-02-<slug>/`, ...) |

---

## 4. Playbooks Rápidos (O que fazer quando receber um pedido)

### Playbook A — "Crie uma edição sobre [ideia]" ou "Nova ED. XX"
1. Verifique o último número em `edicoes/` (se vazio, comece em `ed-01-<slug>`).
2. Leia [`docs/WORKFLOW_EDICAO.md`](docs/WORKFLOW_EDICAO.md) e [`prompts/GOOGLE_FLOW_STYLE_LOCK.md`](prompts/GOOGLE_FLOW_STYLE_LOCK.md).
3. Copie os 4 arquivos de `templates/edicao-modelo/` para `edicoes/ed-XX-<slug>/`:
   - `00-brief.md` (Ideia, ângulo criativo-inteligente, Bíblia Visual da edição)
   - `01-reel-flow.md` (4 cenas 9:16 com prompts em inglês travados na paleta + áudio/SFX + texto da micro-abertura e tela final + instruções CapCut)
   - `02-carrossel-ilustrativo.md` (5–7 slides `4:5` com modo visual A ou B, texto mínimo e prompt de imagem por slide)
   - `03-carrossel-artigo.md` (6–8 slides `4:5` respeitando máx. 55 palavras/slide, Slide 04 em quebra dark `#141312` + texto completo de legenda)
4. Garanta que os 3 formatos contam a **mesma história por ângulos complementares** (Cena → Lookbook → Ensaio).

### Playbook B — "Gere um template HTML/SVG de carrossel ou peça visual"
1. Carregue os tokens de [`tokens/brand-tokens.css`](tokens/brand-tokens.css).
2. Siga rigorosamente as margens e regras de [`docs/IMAGE_APPLICATION.md`](docs/IMAGE_APPLICATION.md).
3. Reutilize os SVGs oficiais de `assets/brand/` (ou incorpore sua geometria inline) sem alterar as 5 cores.
4. Nunca use URLs externas de imagem quebráveis ou cores fora da paleta.

### Playbook C — "Crie/melhore uma ferramenta ou automação de vídeo/carrossel"
1. Leia [`docs/MOTION_BUMPER.md`](docs/MOTION_BUMPER.md) e [`tokens/brand-tokens.json`](tokens/brand-tokens.json).
2. Respeite as dimensões exatas: Reel `1080×1920` (safe zone topo `220px`, base `340px`), Carrosséis `1080×1350`.
3. Mantenha o princípio do projeto: **custo enxuto, portável e compatível com geração de vídeo no Google Flow + finalização ágil**.

---

## 5. Checklist de Auditoria Antes de Concluir Qualquer Entrega

- [ ] A paleta usa **apenas** `#F2EDE4`, `#141312`, `#2A2826`, `#A89F91` e `#C84B28` (≤10%)?
- [ ] Zero ocorrência de `#FFFFFF`, `#000000` ou tons neon?
- [ ] As fontes são `Bricolage Grotesque` + `Instrument Serif` (itálico no destaque) + `Space Mono`?
- [ ] Todos os prompts do Flow/Imagem terminam com o bloco de trava cromática (`35mm Kodak Portra 400`, `warm off-white`, `charcoal shadows`, `subtle terracotta`)?
- [ ] O Reel começa direto na ação (micro-carimbo de 1.4s) e deixa a vinheta completa (2.4s) para o final?
- [ ] O Carrossel Artigo tem no máximo 55 palavras por slide e Slide 04 em quebra dark (`#141312`)?
