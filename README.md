# AnimaFelt

378 moldes de feltro imprimíveis em tamanho real (A4, PDF vetorial, imprimir a 100%), organizados em 10 categorias, mais uma plataforma web para navegar pela biblioteca.

## Conteúdo

- `site/` — plataforma (HTML/CSS/JS estático): busca, filtros, favoritos, "feitos", miniaturas e downloads.
  - `site/pdf/` — `AnimaFelt_COMPLETO.pdf` (444 páginas), os 10 PDFs por categoria e o guia de uso.
  - `site/catalog.json` e `site/catalogo_moldes.csv` — catálogo dos 378 moldes.
- `gerador/` — código Python que gera os moldes e os PDFs (shapely + reportlab + matplotlib).
  - Os caminhos em `gerador/src/*.py` apontam para `/home/user/...`; ajuste-os antes de rodar.

## Categorias

Alfabeto (26) · Números (10) · Formas (21) · Animais (89) · Natureza (39) · Alimentos (45) · Veículos (26) · Casa e Objetos (48) · Atividades Quiet Book (42) · Fantasia e Datas (32)

## Ver a plataforma

```bash
cd site && python3 -m http.server 8000
```
