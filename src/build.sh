#!/bin/sh
# builds ../index.html from template.html (run from src/)
python3 data.py >/dev/null && python3 - <<'P'
t=open('template.html').read(); d=open('stock.json').read().replace('<','\\u003c')
open('../index.html','w').write(t.replace('__DATA__',d))
P
rm -f stock.json
