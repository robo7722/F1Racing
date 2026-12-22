# Syntaxprüfung von index.html im aktuellen Ordner
node -e "
const s=require('fs').readFileSync('index.html','utf8');if(/^<<<<<<<|^>>>>>>>/m.test(s)){console.log('KONFLIKTMARKEN');process.exit(1)}const m=[...s.matchAll(/<script type=\"module\">([\s\S]*?)<\/script>/g)];require('fs').writeFileSync('$1',m.map(x=>x[1]).join('\n'))" && node --check $1 && echo SYNTAX_OK || exit 1
python tools/pruefen/reihenfolge.py | grep -v "wzCNahM\|: licht \|: oben \|: feld \|Funde:"
exit 0
