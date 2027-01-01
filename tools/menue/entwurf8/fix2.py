f='alt330/index.html'; s=open(f,encoding='utf8',newline='').read()
a="if ((k === 'team' || k === 'driver' || k === 'track'"
i=s.index(a); j=s.index('\n',i); line=s[i:j]; assert s.count(a)==1
new=line.replace("k === 'track'","k === 'track' || k === 'race'",1) if "k === 'race'" not in line else line
s=s[:i]+new+s[j:]
open(f,'w',encoding='utf8',newline='').write(s)
