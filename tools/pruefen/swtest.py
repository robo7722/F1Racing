import sys,os,re,json,hashlib,threading,subprocess,tempfile,shutil,time
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
S=os.path.dirname(os.path.abspath(__file__)); W=sys.argv[1]; P=int(sys.argv[2]); LOG=[]; ERG=[]; ph=['?']
sw=open(W+'/sw.js',encoding='utf-8').read(); lack=open(W+'/textures/lack.jpg','rb').read()+b'\0neu'
neu=sw.replace("f1-rennen-3.11'","f1-rennen-9.99'"); neu,n=re.subn(r"('textures/lack.jpg':)'\w+'",lambda m:m[1]+"'"+hashlib.sha256(lack).hexdigest()[:16]+"'",neu); assert n==1
neu,n=re.subn(r"('textures/metall.jpg':)'\w+'",r"\1'0000000000000000'",neu); assert n==1   # Server liefert „falsche“ Fassung
sw=sw.replace("f1-rennen-3.10'","f1-rennen-3.11'")
HTML='''<script>(async()=>{const M=[],sl=ms=>new Promise(r=>setTimeout(r,ms));const ph=p=>fetch('/__ph?'+p);
const reg=async f=>{const t=performance.now();await navigator.serviceWorker.register(f,{scope:'./',updateViaCache:'none'});for(;;){const r=await navigator.serviceWorker.getRegistration('./');if(r&&r.active&&r.active.state==='activated'&&r.active.scriptURL.endsWith(f)&&!r.installing&&!r.waiting)break;if(performance.now()-t>40000){M.push('ZEIT '+f);break}await sl(100)}await sl(700);
const o={};for(const k of await caches.keys())o[k]=(await (await caches.open(k)).keys()).length;M.push([f,Math.round(performance.now()-t),o])};
try{await ph('alt310');await reg('sw_alt.js');await ph('umstieg');await reg('sw.js');await ph('nutzung');
for(let i=0;i<2;i++){const r=await fetch('textures/wz_vegas.jpg');M.push(['wz',r.status,(await r.arrayBuffer()).byteLength])}
const rg=await fetch('menu.mp3',{headers:{Range:'bytes=10-19'}});M.push(['range',rg.status,(await rg.arrayBuffer()).byteLength]);
await ph('update');await reg('sw_neu.js');await ph('danach');const l=await fetch('textures/lack.jpg');M.push(['lack',(await l.arrayBuffer()).byteLength]);
const c=await caches.open('fr-dateien');M.push(['falsch gespeichert',(await c.keys()).some(q=>q.url.includes('metall.jpg'))]);const m=await fetch('textures/metall.jpg');M.push(['metall',m.status]);
}catch(e){M.push(String(e))}await fetch('/__erg',{method:'POST',body:JSON.stringify(M)})})()</script>'''
class H(SimpleHTTPRequestHandler):
    def __init__(s,*a): super().__init__(*a,directory=W)
    def log_message(s,*a): pass
    def out(s,b,t):
        s.send_response(200); s.send_header('Content-Type',t); s.send_header('Content-Length',str(len(b))); s.end_headers(); s.wfile.write(b); LOG.append((ph[0],s.path,len(b)))
    def do_POST(s): ERG.append(s.rfile.read(int(s.headers['Content-Length'])).decode()); s.out(b'1','text/plain')
    def do_GET(s):
        q=s.path.split('?')[0]
        if q=='/__ph': ph[0]=s.path.split('?')[1]; return s.out(b'1','text/plain')
        if q=='/t.html': return s.out(HTML.encode(),'text/html; charset=utf-8')
        if q=='/sw_alt.js': return s.out(open(S+'/sw_alt.js','rb').read(),'text/javascript')
        if q=='/sw.js': return s.out(sw.encode(),'text/javascript')
        if q=='/sw_neu.js': return s.out(neu.encode(),'text/javascript')
        if q=='/textures/lack.jpg' and ph[0] in('update','danach'): return s.out(lack,'image/jpeg')
        f=s.translate_path(s.path); f=f+'/index.html' if os.path.isdir(f) else f
        if os.path.isfile(f): return s.out(open(f,'rb').read(),s.guess_type(f))
        s.send_error(404)
srv=ThreadingHTTPServer(('127.0.0.1',P),H); threading.Thread(target=srv.serve_forever,daemon=True).start()
b=next(x for x in [r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',r'C:\Program Files\Microsoft\Edge\Application\msedge.exe'] if os.path.exists(x))
prof=tempfile.mkdtemp(prefix=f'f1qc-{P}-'); pr=subprocess.Popen([b,'--headless=new','--user-data-dir='+prof,'--no-first-run','--disable-sync',f'http://127.0.0.1:{P}/t.html'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
t=time.time()
while not ERG and time.time()-t<95: time.sleep(.3)
subprocess.run(['taskkill','/F','/T','/PID',str(pr.pid)],capture_output=True); time.sleep(1); shutil.rmtree(prof,ignore_errors=True)
for e in (json.loads(ERG[0]) if ERG else ['KEIN ERGEBNIS']): print(e)
for k in dict.fromkeys(x[0] for x in LOG):
    L=[x for x in LOG if x[0]==k and not x[1].startswith('/__')]; print(k,len(L),'Abrufe',round(sum(x[2] for x in L)/1e6,2),'MB',[x[1][:45] for x in L][:9])
