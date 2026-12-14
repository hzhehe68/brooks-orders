# Brooks team orders: source
- data.py: stock tables + wholesale PRICES. `python3 data.py` writes stock.json.
- template.html: page source. Build index.html with `cd src && ./build.sh` (replaces `__DATA__` with stock.json contents, escaping `<` as `\u003c`).
- orders.gs: Apps Script on the form response sheet (onFormSubmit) that appends rows to Order Here.
Deploy: commit index.html to main (GitHub Pages).
