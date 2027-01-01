import re
s=open('alt330/index.html',encoding='utf8',newline='').read(); css=open('alt330/skin.css',encoding='utf8').read()
s=s.replace('<link rel="stylesheet" href="skin.css">\n','')
s=re.sub(r'<style id="skin">.*?</style>\n','',s,flags=re.S)
i=s.index('<body'); s=s[:i]+'<style id="skin">'+css+'</style>\n'+s[i:]
open('alt330/index.html','w',encoding='utf8',newline='').write(s)
