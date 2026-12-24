# konflikte_wort.py : führt Merge-Konflikte in index.html wortweise zusammen (sehr lange Zeilen). Vorher: git checkout --conflict=diff3 index.html
import re,subprocess,tempfile,os
s=open('index.html',encoding='utf-8',newline='').read().split('\n'); o=[]; i=0
Z=lambda L:'\n'.join(t for t in re.split(r'(?<=[\],;{}() ])',('\x01'.join(L)).replace('\n','')) if t)+'\n'
while i<len(s):
    if not s[i].startswith('<<<<<<<'): o.append(s[i]); i+=1; continue
    e=next(k for k in range(i,len(s)) if s[k].startswith('>>>>>>>')); b=next(k for k in range(i,e) if s[k].startswith('|||||||')); m=next(k for k in range(b,e) if s[k]=='=======')
    d=tempfile.mkdtemp(); 
    for n,L in zip('abc',(s[i+1:b],s[b+1:m],s[m+1:e])): open(f'{d}/{n}','w',encoding='utf-8',newline='').write(Z(L))
    r=subprocess.run(['git','merge-file','-p','--diff3',f'{d}/a',f'{d}/b',f'{d}/c'],capture_output=True); t=r.stdout.decode()
    print(f'Zeile {i+1}: {r.returncode} Restkonflikte')
    if r.returncode: print(t[max(0,t.find('<<<<<<<')-200):][:2500]); o+=s[i:e+1]
    else: o+=t.replace('\n','').split('\x01')
    i=e+1
open('index.html','w',encoding='utf-8',newline='').write('\n'.join(o))
