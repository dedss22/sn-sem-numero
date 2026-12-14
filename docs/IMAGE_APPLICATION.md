# Aplicação Oficial em Imagens (`S/N` · Direção 07)

Este documento define **exatamente** como a identidade visual da **Proposta 07** é aplicada sobre fotos, cenas geradas por IA (Whisk/Imagen/Flow) e slides tipográficos em **4 contextos distintos**.

---

## 1. Capa de Reel (`9:16` — `1080×1920`)

*Objetivo: funcionar tanto no feed 4:5 (corte central `1080×1350`) quanto na aba Reels (`1080×1920`).*

- **Zona segura do grid 4:5:** Todo texto principal e o carimbo da capa precisam caber nos `1080×1350` centrais (entre `y: 285px` e `y: 1635px`).
- **Camadas (de baixo para cima):**
  1. **Frame protagonista** extraído do vídeo do Google Flow (já tratado no preset quente).
  2. **Vinheta de leitura inferior:** gradiente linear de `transparent` até `#141312` (`88%` de opacidade) apenas na metade inferior da zona segura.
  3. **Topo esquerdo:** Etiqueta serrilhada Terracota (`ED. XX // CENA`) em `Space Mono`.
  4. **Canto superior direito:** Carimbo ondulado `ENDEREÇO S/N` (`carimbo-ondulado.svg`) a `85%` de opacidade.
  5. **Manchete (terço inferior da zona segura):** `Bricolage Grotesque 800` em `#F2EDE4` + **1 palavra-chave em `Instrument Serif` itálico `#C84B28`**.
  6. **Rodapé discreto:** `@semnumero.ed` em `Space Mono` `#A89F91`.

---

## 2. Carrossel Ilustrativo (`4:5` — `1080×1350`, 5 a 7 slides)

Os slides ilustrativos alternam entre **2 modos oficiais** para dar ritmo de publicação de arte sem poluir as imagens:

### Modo A — Full-Bleed com Carimbo na Borda *(Capa e Clímax)*
- A imagem ocupa **100% do canvas (`1080×1350`)**.
- **Nunca coloque caixa sólida gigante atrás do texto.** Use apenas gradiente suave em `#141312` onde o texto encosta.
- **Assinatura:** O carimbo circular `ENDEREÇO S/N` ou uma etiqueta serrilhada cruza levemente uma das bordas ou cantos (como se o slide tivesse sido carimbado fisicamente após impresso).
- **Limite de texto:** Máximo de **1 frase curta (3 a 10 palavras)**.

### Modo B — Moldura Selo Postal Picotado sobre Papel *(Slides de Detalhe / Ficha)*
- Fundo **Papel Algodão `#F2EDE4`** ocupando o slide inteiro.
- No centro, uma **moldura escura picotada (`#141312`)** ou moldura fina `1px` em `#A89F91` abriga a imagem em `4:4` ou `4:3`, deixando respiro generoso.
- Abaixo da imagem: legenda curta em `Bricolage Grotesque` + ficha técnica irônica em `Space Mono` (ex.: `REF: S/N-04 • PORTA SEM CHAVE • PORTARIA 02`).
- Um **carimbo ondulado terracota** morde parcialmente a quina da foto, conectando imagem e papel.

---

## 3. Carrossel Artigo (`4:5` — `1080×1350`, 6 a 8 slides)

*Objetivo: criar contraste claro no grid do Instagram (`Coluna 3`) e maximizar salvamentos.*

- **Slide 01 — Capa de Revista:**
  - Fundo `#F2EDE4`, margens `80px`.
  - Topo: etiqueta serrilhada (`ED. XX // ENSAIO`) + `LEITURA • 2 MIN`.
  - Metade superior: Manchete forte em `Bricolage Grotesque 800` (`#141312`) com destaque em `Instrument Serif` itálico (`#C84B28`).
  - Metade inferior: **1 única imagem retangular** (moldura fina `1px` `#A89F91`) com o carimbo circular `S/N` sobrepondo levemente o canto superior direito da foto.
- **Slides 02, 03, 05, 06 — Leitura Limpa:**
  - Sem imagem competindo com o texto. Fundo `#F2EDE4`, máx. **45 a 55 palavras**, `Bricolage Grotesque 400` (`32px`, cor `#2A2826`, entrelinha `1.48`), palavra ou frase-chave destacada em `#C84B28`.
- **Slide 04 — Quebra Dark (o slide mais printado):**
  - Fundo invertido para **`#141312`**, 1 frase marcante centralizada em `Instrument Serif` *itálico* (`68px`, `#F2EDE4`) + 4 linhas onduladas terracota sutis no canto.
- **Slide Final — CTA / Debate:**
  - Fundo `#F2EDE4`, pergunta aberta para comentários + selo `PORTE: LIVRE` + `@semnumero.ed`.

---

## 4. Testador ao Vivo
Para testar qualquer foto ou frame do Google Flow/Whisk antes de abrir o Figma ou Canva, abra [`brandboard/motion-e-imagens.html`](../brandboard/motion-e-imagens.html) e suba a imagem diretamente no **Testador Local de Imagem**.
