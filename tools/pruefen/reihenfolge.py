# reihenfolge.py : meldet in index.html Zugriffe auf Konstanten von buildTrack, die im Text vor ihrer Anlage auf oberster Ebene stehen (häufigster Ladefehler: "Cannot access … before initialization")
# Grob, aber schnell: nur Namen, die genau einmal mit Einrückung 2 (oberste Ebene von buildTrack) angelegt werden; Zugriffe in Funktionskörpern (Pfeil/Funktion auf oberster Ebene angelegt) zählen nicht
import re,sys
L=open('index.html',encoding='utf-8').read().split('\n'); a=next(i for i,l in enumerate(L) if re.match(r'(async )?function buildTrack\(',l)); b=next(i for i in range(a+1,len(L)) if re.match(r'^}',L[i]))
D={}
for i in range(a+1,b):
    m=re.match(r'  (?:const|let) (.*)',L[i])
    if m:
        # alle Namen der (auch langen) Aufzählung auf Klammertiefe 0
        q=re.sub(r"/\*.*?\*/|'(?:[^'\\]|\\.)*'",'0',m.group(1)); t=0; st=['']
        for z in q:
            t+=(z in '([{')-(z in ')]}')
            if z==',' and t==0: st.append('')
            else: st[-1]+=z
        for n in [k.group(1) for k in (re.match(r'\s*([A-Za-z_$][\w$]*) = ',x) for x in st) if k]: D.setdefault(n,[]).append(i)
f=0
for n,w in D.items():
    if len(w)!=1 or len(n)<3: continue
    for i in range(a+1,w[0]):
        l=re.sub(r"/\*.*?\*/|'(?:[^'\\]|\\.)*'|//.*$",'',L[i])
        if re.match(r'  (?:const|let) \w+ = (?:\([^)]*\)|\w+) =>',l) or re.match(r'  function ',l): continue
        if re.search(r'(?<![\w$.])'+re.escape(n)+r'(?:\s*(?:\.|\(|\[)|(?<=\w)\)\s*[;)])',l) and not re.search(r'(?:const|let|var|,|\(|\{)\s*'+re.escape(n)+r'\s*(?:=(?!=)|,|\)\s*=>|\}|\]\s*of)',l): print(f'Zeile {i+1}: {n} wird vor Zeile {w[0]+1} benutzt'); f+=1; break
print('Funde:',f)
