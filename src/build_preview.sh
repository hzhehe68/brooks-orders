#!/bin/sh
# builds the Option B preview into ../preview/index.html (run from src/)
python3 data.py >/dev/null && python3 - <<'P'
t=open('template_b.html').read(); d=open('stock.json').read().replace('<','\\u003c')
h=t.replace('__DATA__',d).replace('src="img/','src="../img/').replace('href="img/','href="../img/').replace("const ROOT='';","const ROOT='../';")
open('../preview/index.html','w').write(h)
P
rm -f stock.json
