import re,sys
S='/tmp/claude-0/s/252742676029/scratchpad/'
ks=sys.argv[2:]; W={}
for l in open(sys.argv[1]):
    m=re.match(r'(\w+) .*?R-G ([-+.\d]+)\s+B-G ([-+.\d]+) \| helle Stellen R-G ([-+.\d]+)\s+B-G ([-+.\d]+)',l)
    if m: W[m[1]]=[float(x) for x in m.groups()[1:]]
t=open('index.html').read()
for k in ks:
    r,b,wr,wb=W[k]; i=re.search(r'\n  %s: \{ (elevScale[^\n]*)?asph'%k,t).start(); j=t.index('tint: [',i); e=t.index(']',j); assert e-i<3500,(k,e-i)
    T=[float(x) for x in t[j+7:e].split(',')]; f=lambda d:(128/(128+d))**2.0
    N=[T[0]*f(wr),T[1],T[2]*f(wb)]; g=(0.2126*T[0]+0.7152*T[1]+.0722*T[2])/(0.2126*N[0]+0.7152*N[1]+.0722*N[2]); N=[round(x*g,3) for x in N]
    t=t[:j+7]+', '.join('%g'%x for x in N)+t[e:]
    m=re.search(r'(ASPH_X\.%s = |\b%s: *)\{ b: (\d+), c: (\d+), t: \[([^\]]*)\]'%(k,k),t); a=int(m[2])+int(m[3])/2; Q=[float(x) for x in m[4].split(',')]
    O=[round(Q[0]-(r-wr)*a/128,1),Q[1],round(Q[2]-(b-wb)*a/128,1)]; t=t[:m.start(4)]+', '.join('%g'%x for x in O)+t[m.end(4):]
    print(k,T,'->',N,Q,'->',O)
open('index.html','w').write(t)
