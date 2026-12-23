# konflikte.py : zeigt in index.html je Merge-Konflikt nur die abweichenden Stellen der (oft sehr langen) Zeilen
s=open('index.html',encoding='utf-8',newline='').read().split('\n'); i=0
import difflib
while i<len(s):
    if s[i].startswith('<<<<<<<'):
        j=next(k for k in range(i,len(s)) if s[k].startswith('>>>>>>>')); m=next(k for k in range(i,j) if s[k].startswith('=======')); A,B=s[i+1:m],s[m+1:j]; print(f'== Zeile {i+1}: unser {len(A)}, fremd {len(B)} Zeilen')
        for t,a1,a2,b1,b2 in difflib.SequenceMatcher(None,A,B,False).get_opcodes():
            if t=='equal': continue
            for n in range(max(a2-a1,b2-b1)):
                a=A[a1+n] if a1+n<a2 else ''; b=B[b1+n] if b1+n<b2 else ''; k=0
                while k<min(len(a),len(b)) and a[k]==b[k]: k+=1
                e=1
                while e<=min(len(a),len(b))-k and a[-e]==b[-e]: e+=1
                print(' UNSER',a[max(0,k-70):len(a)-e+15][:800]); print(' FREMD',b[max(0,k-70):len(b)-e+15][:800])
        i=j
    i+=1
