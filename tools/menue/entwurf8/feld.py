import subprocess,re,sys
d=subprocess.run(['git','-C','/home/user/F1Racing','show','a77e995','--','index.html'],capture_output=True,text=True).stdout
hunks=re.split(r'(?m)^(?=@@ )',d)[1:]
s=open('neu/index.html',encoding='utf8').read()
pat=re.compile(r'feldBauen|gebaut\(|FELD_OFFEN|gridMenue|const buildAll')
n=0
for h in hunks:
    L=h.split('\n')[1:]
    # Änderungsblöcke innerhalb des Hunks
    i=0
    while i<len(L):
        if L[i][:1] not in '+-' or not L[i]: i+=1; continue
        m=[];p=[]
        while i<len(L) and L[i][:1] in ('+','-'):
            (m if L[i][0]=='-' else p).append(L[i][1:]); i+=1
        if not any(pat.search(x) for x in p): continue
        alt='\n'.join(m); neu='\n'.join(p)
        if m:
            if s.count(alt+'\n')==1: s=s.replace(alt+'\n',neu+'\n'); n+=1
            else: print('NICHT',s.count(alt+'\n'),alt[:120])
        else:
            j=i-len(p)
            vor=L[j-1][1:] if j>0 else None; nach=L[i][1:] if i<len(L) else ''
            if vor is not None and s.count(vor+'\n'+nach)==1: s=s.replace(vor+'\n'+nach,vor+'\n'+neu+'\n'+nach); n+=1
            elif nach and s.count('\n'+nach+'\n')==1: s=s.replace('\n'+nach+'\n','\n'+neu+'\n'+nach+'\n'); n+=1
            else: print('NICHT-EINF',(vor or '')[:80],'|',nach[:80])
print('ersetzt',n)
open('neu/index.html','w',encoding='utf8').write(s)
