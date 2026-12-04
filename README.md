# Site (prévia) da Aurora Boutique de Flores

- **Gerar:** dentro de `site/`, `python3 assets-src/build.py` (index.html, favicon.svg, logo.svg, robots.txt, sitemap.xml) e `python3 assets-src/make_og.py` (og-image.jpg).
- **Logo:** `assets-src/logo_paths.py` converte o letreiro em curvas (Forum para AURORA, Golos Text para o subtítulo) e grava `logo_paths.json`. O rabo do R e a flor de seis pétalas estão no `build.py`. Os paths vão uma vez no `<defs>` da página.
- **WhatsApp:** `WHATSAPP_NUMBER` no fim de `assets-src/index.src.html`. Na prévia fica vazio; quando a loja autorizar, `"5547992451989"` e `PREVIEW = False` no `build.py`.
- **Natal:** a seção, o item do menu, a ocasião e a paleta natalina aparecem de 15/11 a 25/12 (horário de Brasília).
- **Fontes:** Castoro (títulos) e Golos Text (texto), servidas de `fonts/`.
- **Fotos:** do Instagram @auroraflores.sc (posts de 2025 e 2026), só para a prévia. Nenhuma foto de terceiros nem de crianças.
