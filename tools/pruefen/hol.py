# hol.py  name|sitzung/bild|zeit|signatur …  lädt ElevenLabs-Blätter parallel und legt sie als textures/wz_<name>.jpg ab
import sys,subprocess,io
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
S='C:/Users/robo7/AppData/Local/Temp/claude/s/280417928614/scratchpad/el/'
B='https://elevenlabsusercontent.com/database/workspace/2c317533a97a48bbaf5f04454ef10916/content_generation/'
def f(a):
    n,p,z,sig=a.split('|'); t='ElevenLabs_image_seedream-5-5_Texture%s20atlas%s2C%s20_2026-12-22T'
    u=B+p+'/content.png?response-content-disposition=attachment%3B%20filename%3D%22'+t.replace('%s','%')+z.replace(':','%3A')+'.png%22%3B%20filename%2A%3DUTF-8%27%27'+t.replace('%s','%25')+z.replace(':','%253A')+'.png&Expires=1798146000&KeyName=assets-cdn-key-1&Signature='+sig
    subprocess.run(['curl','-s','-f','-m','90','-o',S+n+'.png',u],check=True); im=Image.open(S+n+'.png'); im.convert('RGB').save(f'textures/wz_{n}.jpg',quality=86); return n,im.size
with ThreadPoolExecutor(4) as x: print(list(x.map(f,sys.argv[1:])))
