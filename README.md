# bellezzapharma.github.io

Bellezza Pharma's website (Arabic store layout, English pages under `en/`).

- Products, prices, categories and brands live in `data/products.json`.
- After changing that file, run `python3 tools/build.py` from this folder. It rewrites
  `index.html`, `products.html`, every product page in `p/`, and `sitemap.xml`.
- Payment details and office addresses are in `tools/build.py` (PAYMENT block and the offices section).
